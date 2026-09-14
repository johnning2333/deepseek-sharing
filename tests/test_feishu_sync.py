import contextlib
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
import feishu_sync as f

class ConversionTests(unittest.TestCase):
    def test_list_media_and_table_do_not_swallow_following_text(self):
        source='<ul><li><p><strong>Headline</strong></p><p><img src="token"/>caption</p><p>Background <a href="https://example.com">source</a></p><table><tr><th>H</th></tr><tr><td>V</td></tr></table><p>Conclusion</p></li></ul>'
        xml=f.flatten(source);root=f.parse(xml)
        self.assertEqual(f.text(root),'HeadlinecaptionBackgroundsourceHVConclusion')
        self.assertEqual(len(root.findall('img')),1)
        self.assertEqual(len(root.findall('table')),1)
        self.assertEqual(root[-1].text,'Conclusion')
    def test_attachment_preserves_surrounding_text(self):
        xml=f.flatten('<p>Before<source token="t"/>After.</p>')
        self.assertEqual(f.text(f.parse(xml)),'BeforeAfter.')
        self.assertEqual([n.tag for n in f.parse(xml)],['p','source','p'])
    def test_code_literal_is_not_parsed_as_structure(self):
        xml=f.flatten('<pre><code class="language-python">a &lt; b\nprint(&quot;x&quot;)</code></pre>')
        self.assertEqual(f.parse(xml)[0].get('lang'),'python')
        self.assertIn('a < b',f.parse(xml)[0][0].text)
    def test_single_paragraph_uses_patch_and_ambiguous_text_does_not(self):
        previous='<title>T</title><p>Old</p>';desired='<title>T</title><p>New</p>'
        self.assertEqual(f.patch_plan(previous,desired,'<title>T</title><p id="p1">Old</p>'),[('p1','<p>New</p>')])
        self.assertIsNone(f.patch_plan(previous,desired,'<p id="a">Old</p><p id="b">Old</p>'))
    def test_structural_changes_use_rebuild(self):
        self.assertIsNone(f.patch_plan('<p>A</p>','<p>A</p><p>B</p>','<p id="p">A</p>'))
    def test_verification_detects_link_and_cell_loss(self):
        good='<table><tr><td><a href="https://a">value</a></td></tr></table>'
        bad='<table><tr><td>value</td></tr></table>'
        self.assertNotEqual(f.signature(good),f.signature(bad))
    def test_unchanged_is_zero_calls(self):
        with tempfile.TemporaryDirectory() as d, patch.object(f,'CACHE',Path(d)), patch.object(f,'inventory',return_value={'markdown':'hash'}), patch.object(f,'cli') as cli:
            f.save(Path(d)/'state.json',{'inputs':{'markdown':'hash'}})
            with contextlib.redirect_stdout(io.StringIO()):f.sync(apply=True)
            cli.assert_not_called()
    def test_remote_revision_conflict_stops_before_write(self):
        with tempfile.TemporaryDirectory() as d, patch.object(f,'CACHE',Path(d)), patch.object(f,'inventory',return_value={'markdown':'new'}), patch.object(f,'cli',return_value={'document':{'revision_id':2}}) as cli:
            f.save(Path(d)/'state.json',{'inputs':{'markdown':'old'},'document_id':'d','revision_id':1})
            with self.assertRaisesRegex(ValueError,'Remote revision changed'):f.sync(apply=True)
            self.assertEqual(cli.call_count,1)
            self.assertEqual(cli.call_args.args[1],'+fetch')
    def test_uncertain_write_is_not_replayed(self):
        with tempfile.TemporaryDirectory() as d, patch.object(f,'CACHE',Path(d)), patch.object(f,'inventory',return_value={}), patch.object(f,'cli') as cli:
            f.save(Path(d)/'state.json',{'pending':{'operation':'write'}})
            with self.assertRaisesRegex(ValueError,'pending verification'):f.sync(apply=True)
            cli.assert_not_called()
    def test_apply_text_edit_uses_one_patch_and_full_readback(self):
        before='<title>T</title><p id="p1">Old</p>'
        after='<title>T</title><p id="p2">New</p>'
        with tempfile.TemporaryDirectory() as d, patch.object(f,'CACHE',Path(d)), patch.object(f,'inventory',return_value={'markdown':'new'}), patch.object(f,'prepare',return_value='<title>T</title><p>New</p>'), patch.object(f,'cli',side_effect=[{'document':{'revision_id':1,'content':before}}, {'result':'success','document':{'revision_id':2}}, {'document':{'revision_id':2,'content':after}}]) as cli:
            f.save(Path(d)/'state.json',{'inputs':{'markdown':'old'},'media':{},'document_id':'doc','title':'T','revision_id':1,'xml':'<title>T</title><p>Old</p>'})
            with contextlib.redirect_stdout(io.StringIO()):f.sync(apply=True)
            self.assertEqual(cli.call_count,3)
            self.assertIn('block_replace',cli.call_args_list[1].args)
            self.assertIn('--revision-id',cli.call_args_list[1].args)
            state=json.loads((Path(d)/'state.json').read_text())
            self.assertIsNone(state['pending'])
            self.assertEqual(state['revision_id'],2)

    def test_offline_plan_counts_only_changed_assets(self):
        values={'markdown':'new','article-assets/a.png':'a','article-assets/b.png':'changed','speculative-drafters-comparison.html':'h'}
        with tempfile.TemporaryDirectory() as d, patch.object(f,'CACHE',Path(d)), patch.object(f,'inventory',return_value=values), patch.object(f,'cli') as cli:
            f.save(Path(d)/'state.json',{'inputs':{},'media':{'article-assets/a.png':{'sha256':'a'},'article-assets/b.png':{'sha256':'old'}}})
            out=io.StringIO()
            with contextlib.redirect_stdout(out):f.sync()
            self.assertEqual(json.loads(out.getvalue())['uploads'],['article-assets/b.png'])
            cli.assert_not_called()
if __name__=='__main__':unittest.main()

"""Offer the resolution control only when the rewritten build supports it, and the game's upscaler choice only to games whose shader map holds their own upscaler (an NDSR pack's network: game.py upscaler_keys)."""
from pathlib import Path
import sys,tempfile,unittest
from unittest.mock import patch
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'games'))
import settings

class ResolutionSetting(unittest.TestCase):
    def test_verified_rewrite_required(self):
        with tempfile.TemporaryDirectory() as tmp,patch.object(settings.nacp,'languages',return_value=['en-US']):
            p=Path(tmp)/'main.fixups.tsv'
            for header,supported in [('# BUILD_ID\t3c10ec35c5ef4c3686b4053afb0e58e7\n',False),
                                     ('# DYNAMIC_RESOLUTION\t1\n',True),('',False)]:
                p.write_text(header)
                rows=settings.build('010056B015FE8000',tmp,'unused')['settings']
                dr=[s for s in rows if s['env']=='DM_DYNAMIC_RESOLUTION']
                self.assertEqual(bool(dr),supported)
                if dr:self.assertEqual((dr[0]['kind'],dr[0]['default']),('toggle','0'))
                fps=next(s for s in rows if s['env']=='DM_FPS_TARGET')
                self.assertEqual(fps['default'],'60')
                self.assertEqual(fps['options'],[['30','30 fps'],['60','60 fps']])

class FrameRateOption(unittest.TestCase):
    def test_120_for_a_game_checked_at_that_speed_on_either_platform(self):
        with tempfile.TemporaryDirectory() as tmp,patch.object(settings.nacp,'languages',return_value=['en-US']):
            (Path(tmp)/'main.fixups.tsv').write_text('')
            for gid,platform,has in [('04007EF01F8AE000','mac',True),('04007EF01F8AE000','ios',True),('010056B015FE8000','mac',False),('010056B015FE8000','ios',False)]:   # Fortune's Weave (fps_max 120), NieR:Automata (none)
                with patch.dict(settings.os.environ,{'SETTINGS_PLATFORM':platform}):
                    fps=next(s for s in settings.build(gid,tmp,'unused')['settings'] if s['env']=='DM_FPS_TARGET')
                self.assertEqual(fps['default'],'60',gid)
                self.assertEqual(fps['options'],[['30','30 fps'],['60','60 fps']]+([['120','120 fps']] if has else []),(gid,platform))

class MobilePerformanceSettings(unittest.TestCase):
    oot_build = '# BUILD_ID\te0f3ccfaf50065ae4ea01eb5aeb13b1a\n'

    def test_only_ocarina_on_ios(self):
        cases = (
            ('0400486024DEC000', 'ios', True), ('0400486024DEC000', 'mac', False),
            ('040074A01BF12000', 'ios', False), ('0400C3F00006E000', 'ios', False),
            ('01008CF01BAAC000', 'ios', False), ('010015100B514000', 'ios', False),
        )
        with tempfile.TemporaryDirectory() as tmp, patch.object(settings.nacp, 'languages', return_value=['en-US']):
            (Path(tmp) / 'main.fixups.tsv').write_text(self.oot_build)
            for game, platform, expected in cases:
                with self.subTest(game=game, platform=platform), patch.dict(settings.os.environ, {'SETTINGS_PLATFORM': platform}):
                    rows = settings.build(game, tmp, 'unused')['settings']
                    for env in ('DM_MOBILE_RT_BUDGET', 'DM_OOT_PSO_BOUNDED'):
                        self.assertEqual([r['default'] for r in rows if r['env'] == env], ['0'] if expected else [])
            (Path(tmp) / 'main.fixups.tsv').write_text('# BUILD_ID\t00000000000000000000000000000000\n')
            rows = settings.build('0400486024DEC000', tmp, 'unused')['settings']
            self.assertTrue({'DM_MOBILE_RT_BUDGET', 'DM_OOT_PSO_BOUNDED'}.isdisjoint(r['env'] for r in rows))

    def test_40_fps_requires_oot_profile_and_frame_step(self):
        cases = (('0400486024DEC000', 'ios', True, True),
                 ('0400486024DEC000', 'ios', False, False),
                 ('0400486024DEC000', 'mac', True, False),
                 ('040074A01BF12000', 'ios', True, False),
                 ('0400C3F00006E000', 'ios', True, False),
                 ('01008CF01BAAC000', 'ios', True, False),
                 ('010015100B514000', 'ios', True, False))
        with tempfile.TemporaryDirectory() as tmp, patch.object(settings.nacp, 'languages', return_value=['en-US']):
            for game, platform, has_stub, expected in cases:
                with self.subTest(game=game, platform=platform, stub=has_stub), patch.dict(settings.os.environ, {'SETTINGS_PLATFORM': platform}):
                    (Path(tmp) / 'main.fixups.tsv').write_text(self.oot_build + ('# FRAME_STEP_120\t1\n' if has_stub else ''))
                    rows = settings.build(game, tmp, 'unused')['settings']
                    options = [value for row in rows if row['env'] == 'DM_FPS_TARGET' for value, _ in row['options']]
                    self.assertEqual('40' in options, expected)


class UpscalerSetting(unittest.TestCase):
    def test_only_for_games_naming_their_upscaler(self):
        with tempfile.TemporaryDirectory() as tmp,patch.object(settings.nacp,'languages',return_value=['en-US']):
            (Path(tmp)/'main.fixups.tsv').write_text('')
            for gid,shown in [('040074A01BF12000',True),('0400486024DEC000',True),('040077201BE50000',False),('010056B015FE8000',False)]:
                up=[s for s in settings.build(gid,tmp,'unused')['settings'] if s['env']=='DM_UPSCALER']
                self.assertEqual(bool(up),shown,gid)
                if up:self.assertEqual((up[0]['default'],up[0]['options']),('game',[['game',"Game's own"],['metalfx','MetalFX']]))

if __name__=='__main__':unittest.main()

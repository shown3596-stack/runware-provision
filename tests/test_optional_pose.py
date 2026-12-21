import json
from pathlib import Path
import unittest
from test_provision import p


class OptionalPoseProvisioning(unittest.TestCase):
    def test_individual_moss_selection_includes_control_weights(self):
        root = Path(__file__).resolve().parents[1]
        manifest = json.loads((root / 'dependencies.json').read_text())
        workflows = [w for w in p.discover(root / 'workflows') if 'moss' in w['key']]
        self.assertGreaterEqual(len(workflows), 16)
        for workflow in workflows:
            with self.subTest(workflow=workflow['key']):
                assets, _, issues = p.plan([workflow], manifest)
                self.assertFalse(issues)
                self.assertIn('models/loras/moss_image_sft_pose_control_lora.safetensors', assets)
                self.assertIn('models/loras/moss_image_sft_depth_control_lora.safetensors', assets)
                self.assertIn('models/text_encoders/qwen3.5_9b_w4a8_gptq.safetensors', assets)

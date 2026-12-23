# Qwen Image 2.1 Turbo FP8 (abenzerps) — 23 December 2026

The separate FP8 workflow uses the [abenzerps Turbo checkpoint](https://huggingface.co/abenzerps/Qwen-Image-2.1-Turbo-Quantized/blob/4de83c75b119a35a7f09bd15f824cf4543de45f3/qwen-image-2.1-turbo-fp8.safetensors).
The manifest pins its revision, 7,133,546,412-byte size and SHA-256.
It retains the existing Qwen Turbo text encoder, VAE, prompt enhancer,
cache, eight-step sigma schedule and CFG 1. The helper supports optional
single-photo character conditioning using the same Qwen image encoder as
the INT8 workflow. No additional custom node package is needed.
Live inference and character fidelity comparison are pending.

# MOSS Character reference v2 — experimental

MOSS Image Base DMD 8 Step, all three Kromoss V3 BF16 variants (46K,
12K and 12K MOSSFET V2), and both Juggernaut MOSS Turbo snapshots include
the [CharRef v2 LoRA](https://huggingface.co/7err4/MOSS-Image-CharRef)
as an optional runtime dependency. The helper adapts submitted graphs.
Use native [TextEncodeMOSSImageEdit](https://github.com/Comfy-Org/ComfyUI/blob/master/comfy_extras/nodes_moss_image.py)
in AI-Toolkit mode, which implements the isolated reference KV cache on
ComfyUI 0.49.0. The previous Ostris model patch is incompatible with the
current MOSS implementation (missing pe_embedder) and is no longer needed.
The adapter was trained on illustrations and photographic faces can drift.

Base bypasses DMD and uses 50 Euler steps, sgm_uniform, CFG 3 and core
SkipLayerGuidanceDiTSimple on single layer 22. All accelerated variants retain
their acceleration settings and VAE selection. All use LoRA strength 1,
the vision-capable encoder and an empty negative prompt.

# Krea 2 Turbo OpenPose FP8 10 Step — 21 December 2026

The [source workflow](https://huggingface.co/thedeoxen/Krea-2-pose-controlnet/blob/1da9762ca46e6c9e4014b309bf0147889f10982a/krea2_controlnet_pose.json)
uses DWPose to extract a skeleton from a photo. Artflow supplies a colored
skeleton directly, with dimensions shared by the reference and latent.
The pinned Ostris patch uses KV cache and both encoders use image1 with
index_timestep_zero. The original FP8 UNet, FP8 Qwen3-VL 4B encoder and
Qwen Image VAE are already in the manifest. Only the pose LoRA is applied,
at strength 1 by default, with 10 Euler/simple steps and CFG 1. No depth
adapter or four-step acceleration LoRA is used. Live testing pending.

# MOSS depth conditioning — 21 December 2026

All 14 MOSS image workflows and both dedicated OpenPose experiments include
the pinned [depth LoRA](https://huggingface.co/thedeoxen/MOSS-Image-depth-control-lora)
as an extra model (290,254,336 bytes shared). Its SHA-256 and size come
from publisher LFS metadata. The helper selects one control adapter per
request. Artflow supplies the reference image, so no depth estimator is
required. The author uses Depth Anything V2. The editor's approximate
body depth is experimental and needs a live quality comparison.

# Optional MOSS OpenPose — 21 December 2026

Selecting any of the 14 standard MOSS image workflows includes the pinned
pose LoRA and full multimodal Qwen W4A8 encoder, even without either
dedicated experiment. Shared files are downloaded once. Keep each original
encoder for ordinary generation. The local helper adapts only opted-in jobs
using ComfyUI core TextEncodeMOSSImageEdit and a skeleton image. No pose
detector is needed. Compatibility with each fine-tune needs GPU testing.

# MOSS SFT OpenPose experiments — 21 December 2026

Both workflows take a colored OpenPose skeleton on black, scaled to the
output dimensions. Match the aspect ratio to avoid stretching. Both use
ComfyUI core TextEncodeMOSSImageEdit, full Qwen W4A8 and the
[pose LoRA](https://huggingface.co/thedeoxen/MOSS-Image-pose-control-lora).
No pose detector is required.

- MOSS SFT OpenPose 30 Step Experimental uses INT8 ConvRot, Euler/simple and CFG 4.
- MOSS SFT OpenPose 60K 4 Step Experimental uses BF16, the 60K distillation
  LoRA, manual sigmas and CFG 1. Flux 2 is the default, with MOSSFET V2 optional.

The INT8 checkpoint and pose LoRA use pinned publisher revisions and LFS
hashes. Pose adherence and the combined LoRAs still need GPU verification.

# Original Kromoss restored as a new entry — 21 December 2026

Added `kromoss-original-bf16-11k-dmd2-8-step-2026-12-21.json`, ID
`486f7e7bbb5e4f4ca113d24df4c49420`. The original 11K BF16 model,
DMD2 strength 1, eight Euler/simple steps, CFG 2, full W4A8 encoder,
Flux 2 VAE and Comfy Kitchen attention match the pre-V3 graph. The
selectable MOSSFET V2 decoder remains available with Flux 2 as default.
The model dependencies are already pinned. Offline validation passed.

# Selectable MOSS VAE — 21 December 2026

All 13 MOSS text-to-image workflows now expose a VAE choice through
`API_VAE` on a lazy `ComfySwitchNode`. Each graph provisions both its
original Flux 2 VAE and the pinned full MOSSFET V2 VAE and custom loader.
The MOSSFET comparison workflow retains MOSSFET as its default and offers
the full Flux 2 VAE. All other defaults remain as originally saved.
The helper converts the two allowed choices to a boolean switch, and
the selected decoder is loaded during execution.

# Kromoss V3 12K and MOSSFET V2 — 21 December 2026

Added `kromoss-v3-bf16-12k-8-step-2026-12-21.json`
(ID `96a2d1c50b274dbb81947827fc856df2`) and
`kromoss-v3-bf16-12k-8-step-mossfet-v2-2026-12-21.json`
(ID `2791c2c04f244f5ba26680966ab79e0b`). Both retain the BF16 V3
publisher-style graph with eight Euler/simple steps, CFG 1, the full
W4A8 encoder and the 12K CFG-ramp-negative DMD LoRA at strength 1.
The second uses the full MOSSFET V2 decoder for comparison.

- [12K DMD LoRA](https://huggingface.co/lodestones/Kromoss/blob/main/experimental/README.md),
  revision `6aa0ae3503a073dc1b23d506a188972cc3cb8972`, 1,189,176,800 bytes,
  SHA-256 `0d73315607aaac118bf68951b75f6429c7b47a88284bd33d9a98c6c21ed7583d`.
- [MOSSFET V2](https://huggingface.co/wertz6969/MOSSFET),
  revision `fd1933f38fb7c30c7e9a466d490d5d66c2fb47d2`, 933,561,596 bytes,
  SHA-256 `72a73de0f92d9bc916cc4dfe50d901059d4cbff23fa1782a053637bd01070812`.
  The author's `comfyui_mossfet.py` is installed as the pinned MOSSFET
  custom-node package's `__init__.py`. Its `MOSSFETVAELoader` loads the
  added decoder blocks through native ComfyUI VAE management, using
  the runtime's existing Torch and ComfyUI dependencies.

The custom loader was reviewed and syntax-checked, and workflow substitution
and provisioning were validated offline. Live node registration, decoder
execution and image quality remain unverified.

# Kromoss V3 INT8 four-step removal — 21 December 2026

Removed the INT8 46K four-step workflow and its exclusive INT8 OPD-priming
diffusion checkpoint declaration. The BF16 V3 46K eight-step workflow and
shared 46K LoRA remain selected options. Installed model files are not affected.

# Kromoss V3 BF16 46K 8 Step — 21 December 2026

Added `kromoss-v3-bf16-46k-8-step-2026-12-21.json`
(ID `332e4533d2c24032ba26bc599d1bf35a`), matching the settings in
the [publisher's simple ComfyUI graph](https://huggingface.co/lodestones/Kromoss/blob/6aa0ae3503a073dc1b23d506a188972cc3cb8972/kromoss_simple_workflow.json).
The older 11K model and DMD2 LoRA are replaced with the recommended V3
OPD-priming BF16 model and 46K static-CFG DMD LoRA at strength 1.
The eight Euler/simple steps, CFG 1, full W4A8 Qwen encoder, full Flux 2 VAE,
and Comfy Kitchen attention backend follow the publisher graph. Artflow
provides dimensions and automatic seeds through its existing API controls.

The BF16 checkpoint is pinned at revision `6aa0ae3503a073dc1b23d506a188972cc3cb8972`,
size 10,164,655,808 bytes, published SHA-256
`9aaf2388ea79a4fcf08fc64a39ce1523fa39b96dcdcfcb8ad04cd614b0bfe612`.
The other weights are shared with the existing library. Substitution and
provisioning checks are offline; GPU performance and image quality remain
unverified.

# Dirty Moss V3 INT8 — 21 December 2026

Added `dirty-moss-v3-int8-2026-12-21.json` (ID `05b657e1d7f54c60a674f93ba72888f9`),
using the native MOSS text-to-image graph with the author's preferred
25 ER SDE/simple steps, CFG 2.5, native shift 5, and 1152 × 1440 defaults.
It shares the W4A8 text-only Qwen 3.5 9B encoder and Flux 2 small VAE.

The [V3 INT8 checkpoint](https://civarchive.com/models/3015644?modelVersionId=3511181)
is available from the Hugging Face mirror `plagiarism/stash2`, pinned at
`0d222fb33508f293073ff33d1d04efc6cfbf0b42`. Its 5,413,715,446-byte file
`Dirty-MossV3-CONVROT8.safetensors` has published SHA-256
`e8113cc0bba8b8987f5b144efc89b4865d893f57b936d7d7dd6674cc1f902f5e`,
matching the Civitai archive. Workflow substitution was checked offline;
installation and GPU inference remain unverified.

# MOSS turbo workflows — 21 December 2026

Added three dated text-to-image variants for comparison with the earlier
Kromoss and SFT 30K entries:

- `kromoss-v3-int8-46k-4-step-2026-12-21.json` (ID `8f87ef74f0264f3aa7eff34667427f31`):
  Kromoss v3 OPD-priming INT8, matched 46K DMD LoRA at strength 1, four
  Euler/simple steps, CFG 1 and native MOSS shift 5. Steps and CFG remain
  editable. [Publisher](https://huggingface.co/lodestones/Kromoss).
- `moss-image-sft-21k-2-step-2026-12-21.json` (ID `c65e20eeacd5440ebc576d35f77599cf`):
  SFT BF16 with the 21K ComfyUI LoRA at strength 1 and fixed Euler sigmas
  `1.0, 0.91, 0.0`, using BasicGuider.
  [Publisher](https://huggingface.co/lvladikov/MOSS-SFT-Distill-2step-LoRA).
- `moss-image-sft-60k-4-step-2026-12-21.json` (ID `6b9de506eeb34d06a5a37624a197625a`):
  SFT BF16 with the 60K ComfyUI LoRA at strength 1 and fixed Euler sigmas
  `1.0, 0.91, 0.717, 0.024, 0.0`, using BasicGuider.
  [Publisher](https://huggingface.co/lvladikov/MOSS-SFT-Distill-4step-LoRA).

The new variants share the existing W4A8 GPTQ text-only Qwen 3.5 9B
encoder and Flux 2 small VAE. The four new assets have pinned Hugging Face
revisions and published SHA-256 digests. Workflow substitution was verified
offline. Pod installation, inference and A5000 performance are unverified.

# Ideogram 4.6 INT8 DMD2 2 Step — 21 December 2026

Added `ideogram-4-6-int8-dmd2-2-step.json`, ID `4096d0c13465476387308649e88bf18e`,
derived from the INT8 text-to-image workflow. It applies the converted DMD2
LoRA to the diffusion model at strength 1.0 and uses two Euler steps with
the native Ideogram scheduler. Magic Prompt defaults to disabled.

The [ComfyUI conversion](https://huggingface.co/siraxe/FUSION_ideogram_4.6)
of [Linoy's DMD2 adapter](https://huggingface.co/linoyts/Ideogram-4.6-dev-DMD2-2steps)
is pinned at revision `5d7278e833eb93a53bf3540aa25598399ad7cfa7`.
File `Ideogram46_dev_DMD2_2steps_comfy.safetensors` has 140,395,160 bytes
and published SHA-256 `da3ca8f565a96e2c4d94346a4f7185c41089b8da043174caef8583385201f721`.
The base model, text encoder and VAE are shared. Workflow substitution
was validated offline; the two-step INT8 combination awaits GPU testing.

# Juggernaut MOSS Turbo V1 INT8 — 16 December 2026

Added `juggernaut-moss-turbo-v1-int8.json` (ID `8da232c4581b4ea4a533353caf0d457a`).
The supplied text-to-image graph uses seven Euler/simple steps, CFG 1, and
the shared Flux 2 small VAE. Prompt fields and dimensions are editable, with
a 704 × 704 default from the original square resolution selector.

The manifest pins Kandoo’s INT8 ConvRot Turbo checkpoint and PotatoForge’s
Qwen3.5 9B W4A8 text-only encoder to their Hugging Face revisions and SHA-256
digests. The encoder requires ComfyUI with `asym_w4a8_int8` support. Its
publisher tested it on ComfyUI 0.48.0. Both new model files were checksum
verified on Pod `63.141.33.148:22001`. The workflow has been validated offline.

# MOSS Image Base DMD 8 Step: editable steps — 7 November 2026

The existing Base DMD workflow exposes `API_STEPS`, retaining its original default of 8. Its model, eight-step LoRA, sampler, conditioning and other defaults are unchanged. The app and provisioning snapshots are synchronized; alternate step counts have not been evaluated on a GPU. Rapid MOSS SFT 4 Step and MOSS Image SFT 4 Step already had editable steps; Rapid MOSS retains its adapter-enforced maximum of 4.

# Krea 2 Turbo FP8 4-Step: chk00133000 — 7 November 2026

Updated the existing four-step workflow (ID `f3c446383d81447799b5d3519b39d5a3`) to the creator's chk00133000 adapter, preserving its prompt and resolution parameters, FP8 model, BF16 text encoder, four steps, CFG and sampler. The creator's [checkpoint metadata](https://huggingface.co/lvladikov/Krea2-Turbo-Distill-4step-LoRA/blob/d4d6c8e9edb60587f9f6531b89995e668d5982dc/krea2_turbo_4step_rank_64_lora_checkpoint_info.md) identifies the new weights. The revision is `d4d6c8e9edb60587f9f6531b89995e668d5982dc`, SHA-256 `27a3d1644fa1a8c137b8549591e50acc4746f8e9bc736fccff80e506a8ee8ac7`, size 438,141,176 bytes. The local destination has a versioned name so existing files can coexist and provisioning does not overwrite user data. Source metadata and workflow substitution were checked; the model has not been installed or GPU-tested in this update. Changes remain local until publication.

# CyberRealistic Z Image Turbo v8 Q4 GGUF — 31 October 2026

Added `cyberrealistic-z-image-turbo-v8-q4-gguf.json`, ID
`2a76ecde380742fda593e815aee403d5`. It uses the submitted Z-Image Power
Nodes graph at eight steps, with turbo creativity and noise injection enabled
at the user's request. Positive prompt and dimensions are editable; there is
no negative-conditioning input. The model publisher recommends dimensions
on a 32-pixel grid, which the app enforces.

The [community GGUF package](https://huggingface.co/gimly13/z-image-cyberrealistic-v8-gguf)
is pinned at `4871efa8407aad73585053a373461c5abaae1723`. The Q4 diffusion
model is 5,151,107,136 bytes, SHA-256
`a5ce7463f8fa20451cb9dac6b9007907fbcb0f63803b190a7cde4ee54bfb2f4b`;
the Q4 text encoder is 2,497,281,312 bytes, SHA-256
`f6f851777709861056efcdad3af01da38b31223a3ba26e61a4f8bf3a2195813a`.
The shared Z-Image VAE remains unchanged. Pinned Power Nodes and ComfyUI-GGUF
are required; the latter is an explicit dependency of the former's GGUF loaders.
These model files were installed and verified on the current Pod; this particular
sampler configuration has not been GPU-tested. The sampler schema accepts seeds
1 through 2^64−1, while the app can exceptionally generate 0; such a draw would
be rejected by ComfyUI.

# CyberRealistic Krea 2 v4 FP8 selective sync — 30 October 2026

Added `cyberrealistic-krea-2-v4-fp8.json`, ID
`f9fe064c8ca84874b578dcf52e0b592b`, using eight Euler/simple steps,
CFG 1, zeroed negative conditioning and 1024 × 1024 defaults. The FP8
Krea text encoder and Qwen VAE are shared. The supplied API graph is the
source; the Pod checkpoint was previously downloaded and checksum verified.

The FP8 checkpoint is installed as `krea2Cyberrealistic_v40_fp8.safetensors`.
The creator's Civitai endpoint requires authentication, so the manifest pins
[a Hugging Face mirror](https://huggingface.co/gimly13/krea2-turbo-cyberrealistic-v4-nvfp4-gguf)
at revision `b23d853be3444e621a74e5955727643abf8bf416`; its SHA-256
`abb1af0bdb2245b969ad0e202e05e1eda8be28f74700b689cbae7f95d5bf36f8`
matches [the creator's published v4 FP8 hash](https://cyberdelia.nl/models/cyberrealistic-krea-2).
The file is 13,485,173,736 bytes. This graph has not been GPU-tested.

# Krea workflow cleanup — 30 October 2026

Removed the standard Turbo FP8, BF16 three-step and Turbo Realism LoRA
snapshots from the app and provisioning libraries. The FP8 four-step and
Realism FP8 checkpoint workflows remain. The BF16 Turbo model, three-step
adapter and Turbo realism adapter manifest declarations are no longer used
and were removed; shared FP8 Turbo, encoder, VAE and Darkbrush declarations
remain. These are library changes only; installed Pod files were not removed.

# Krea 2 Turbo FP8 Realism LoRA selective sync — 30 October 2026

Added `krea-2-turbo-fp8-realism-lora.json`, ID
`150d5fa5a18c49a8bd544c2db0eba96b`. This uses the shared Krea Turbo FP8
checkpoint, FP8 text encoder and Qwen VAE, with the realism LoRA enabled at
0.8, eight Euler/simple steps, CFG 1 and prompt refinement disabled. Its
square selector resolves to 1024 × 1024; the app exposes width and height.
The distinct Krea 2 Realism checkpoint workflow is retained.

The LoRA is pinned to [gokaygokay/Krea-2-Realism-LoRA](https://huggingface.co/gokaygokay/Krea-2-Realism-LoRA),
revision `32f0436ac10e985134364e7555898c9f121a46ce`, SHA-256
`6c38a7934c54a56e0f67753660a4500a094d6dce28a0ee4a0d1dc9f4975d32d2`,
469,288,512 bytes. The installed Pod file was checksum-verified earlier;
this graph has not been GPU-tested in this sync.

# Krea 2 Turbo FP8 4-Step LoRA selective sync — 30 October 2026

Added `krea-2-turbo-fp8-4-step-lora.json`, ID
`f3c446383d81447799b5d3519b39d5a3`, retaining four Euler/simple steps,
CFG 1 and zeroed negative conditioning. The FP8 Turbo diffusion model, BF16
Qwen3 VL encoder and Qwen VAE are shared with existing workflows.

The new ComfyUI-format adapter is pinned to publisher revision
`9adb4934b88a2ea35aac4e443a668fe0dffbc190`, SHA-256
`7590b2d2772f45d7b1252124c63918b1b807e93fbf9eab20546fa7233b4dc482`
and size 438,140,968 bytes, from
[lvladikov/Krea2-Turbo-Distill-4step-LoRA](https://huggingface.co/lvladikov/Krea2-Turbo-Distill-4step-LoRA).
The publisher describes this as a four-step Turbo adapter. This particular graph
and FP8 combination have not been GPU-tested in this sync.

# Krea 2 Turbo BF16 3-Step LoRA selective sync — 29 October 2026

Added `krea-2-turbo-bf16-3-step-lora.json` from the app with ID
`230b2790938a420db70fb932eb3cf0f9`. The graph retains three Euler/simple
steps, CFG 1, zeroed negative conditioning and the original 1024-square defaults.
The publisher identifies the supplied BF16 model and ComfyUI-format rank-64
adapter for this workflow; the adapter is a checkpoint from ongoing training.

Two newly declared files are pinned to publisher repository revisions and SHA-256
from Hugging Face metadata; the BF16 text encoder and Qwen VAE are shared:

- `models/diffusion_models/krea2_turbo_bf16.safetensors`: Comfy-Org/Krea-2,
  revision `1171f4dc7e325bf3734586942e737872506c73e1`, SHA-256
  `78bbf8f4165eda19cea3cb06c78089221932a39e2eed8af9da741f942c47ffb3`, 26,283,332,608 bytes.
- `models/loras/krea2_turbo_3step_rank_64_lora_comfyui.safetensors`:
  lvladikov/Krea2-Turbo-Distill-3step-LoRA, revision
  `4e24ec56cba92ba735b72d2a78de35281d017a0d`, SHA-256
  `619e8a2a7491b2b80a822fac65339a20704d79fd416a262385ac80ca6c5f5a2f`, 438,141,072 bytes.

No model payloads were downloaded; GPU execution and memory use are unverified.

# Krea 2 Realism FP8: editable steps — 29 October 2026

`krea-2-realism-fp8.json` now exposes its existing KSampler steps through
`API_STEPS`, default 6. The workflow ID, model, conditioning, sampler, CFG and
dimension defaults are unchanged. Prompt Fusion uses its existing generic
integer control; the queued snapshot and result metadata retain the chosen
count. The app and provision snapshots match; no dependency changes were made.
Offline checks verify the six-step default, eight-step submission through the
memory-only output path, captured metadata, snapshot isolation and invalid input.
Eight parameter-substitution trials, sync and provisioning tests and a selective
dry run also pass. No GPU comparison has been performed; try six and eight with
the same dimensions and similar prompts when a prepared Pod is available.

# MOSS Image SFT 4 Step: editable steps — 28 October 2026

The existing `moss-image-sft-4-step.json` sampler now exposes `API_STEPS` with
its original default of 4. Prompt Fusion's existing generic integer control
passes the value through the bridge; queued snapshots and generated metadata
retain it. No model, CFG, sampler, image dimensions, or other workflow changed.
The selected app/provision snapshots match and use existing dependencies.

Eight offline substitutions and a bridge test check default 4, chosen 6, actual
mocked ComfyUI submission, captured metadata, workflow edit isolation and invalid
values. No live GPU comparison was performed. The selected Pod was unreachable
when checked; provision and verify the workflow before using it, refresh Prompt
Fusion's workflow list, and compare 4 and 6 at the same dimensions and prompts.
The preference for this workflow is currently disabled; enable it in session
setup after the corrected provisioning snapshot is published. Steps affect time
and quality; author suggestions at higher resolution are starting points rather
than verified results on this Pod. The generic validation currently accepts
integer steps from 1 to 10000.

# RapidMOSS native-loader repair — 28 October 2026

Real user jobs `a599dd41-a59c-4772-8bfe-93c595df0b7e` and
`0866cfc6-1cad-4c18-8426-a369f65db748` produced noisy images with the previous
BF16 graph. The Pod log reported missing separate `layers.*.proj.{q,k,v}.weight`
and unexpected fused `layers.*.proj.qkv.weight` for the Comfy-Org BF16 checkpoint
under `MOSSImageUNETLoader`, leaving core model weights unloaded. This is the
concrete cause addressed, not a claim based on image appearance alone.

The app and selected provisioning snapshot now use ComfyUI's native `UNETLoader`
for the same BF16 checkpoint, native `CLIPLoader` with `moss_image` and Comfy-Org
INT8 encoder, shared `flux2-vae.safetensors`, and `BasicGuider` as the RapidMOSS
author recommends. The native adapter detects `comfy.ldm.moss_image.model.MOSSImage`
and handles fused QKV. The original prompt, dimensions, output, adapter, four
steps, and strength remain unchanged. Prior custom-loader graph is preserved in
`../workflow-imports/rapid-moss-sft-bf16-custom-loader.json`.

Source review, live Pod log diagnosis, eight offline substitutions, link checks,
selective app/provision parity, 20 sync tests, 22 provisioning tests, 12 native
batch tests and installation dry runs passed. These do not prove visual quality
or GPU inference. After supplying the missing native encoder and VAE to the Pod,
refresh Prompt Fusion workflows and test a single image; check for no missing or
unexpected model weights in ComfyUI logs and record the output and prompt ID.
Native batch output quality is unverified. Publishing the corrected provisioning
snapshot remains a separate action; selective sync retains unrelated dependencies.

# Rapid MOSS BF16 correction — 28 October 2026

The saved Rapid MOSS SFT 4 Step graph now selects the shared Comfy-Org
`moss_image_sft_bf16.safetensors` instead of the supplied nif0 INT8 diffusion
file. The [adapter author](https://huggingface.co/darask0/MOSS-Image_4-step_adapter_lora/blob/main/comfyui/rapid-moss/README.md)
recommends SFT BF16 and does not validate INT8 diffusion models. The existing
MOSSImageUNETLoader, quantized text encoder, VAE, adapter and four-step sampling
remain as supplied. ScheduledCFGGuidance stays at CFG 1; the author recommends
BasicGuider, so this specific guidance path still requires a live comparison.
The selective sync retains the unused INT8 manifest record without pruning.
The six required model/adapter files total ~16.95 GB; the BF16 model is shared
with MOSS Image SFT 4 Step. GPU execution, batching and RAM/VRAM use have not
been verified. The earlier Pod inspection established loader filename choices,
not actual BF16 inference. Provision or verify the corrected selection on a
prepared Pod and run a single-image smoke test when authorized. This revision is
local until published. Earlier 27 October details describe the original graph.

# Rapid MOSS SFT 4 Step — 27 October 2026

Selective sync adds `rapid-moss-sft-4-step.json` (ID
`4a76a6a398fc453489c33b21acb6c064`). It preserves the supplied RapidMOSS
adapter, four steps, ScheduledCFGGuidance and zeroed negative conditioning.
The positive prompt and dimensions are editable, defaulting to the supplied text
and 1328 × 1024; the helper supplies fresh seeds. The malformed API export's three
missing class names and UNKNOWN inputs were resolved using the connected Pod's
actual `/object_info` schemas. Original: `../workflow-imports/rapid-moss-sft.original.json`.

The manifest pins the six required model/adapter files (~12.20 GB) and the three
custom node packages to the versions installed on the current Pod. The adapter
files are explicit extra models because the graph selects an adapter directory,
not its internal files. RapidMOSS and MOSS-Image are published as repository
subdirectories: the installer now downloads and checks their individually pinned
source files. KJNodes remains a pinned Git checkout. Existing files with mismatched
checksums are refused rather than overwritten. Installed model/adapter files and
node classes were verified on the connected Pod; the parameterized graph was also
checked against its live schema and dropdown choices. Offline substitution,
selective sync/check, installer and sync tests and dry runs passed.

GPU generation, native batching, output quality and performance remain untested.
The adapter author recommends BasicGuider; the supplied ScheduledCFGGuidance
settings are preserved pending an actual test. Start with one image. When live
inference is authorized, check the queue, submit a small generation through the
normal helper, and record prompt ID, exact seed, output and errors; do not silently
retry uncertain jobs. This sync is local; publish the provisioning repository before
using it on a replacement Pod. The new workflow is disabled by default for automatic
provisioning; explicitly select it when required.

# MiniMax H3 Turbo Text to Image — 27 October 2026

Selective sync adds `minimax-h3-turbo-text-to-image.json`, ID
`6017bfa8dd9b41208fca8d6d594fac40`, with four files from
[Comfy-Org/MiniMax-H3](https://huggingface.co/Comfy-Org/MiniMax-H3/tree/e5eb578a89295337b8ff433a035929ce0279e0b6),
pinned by revision and publisher file-page SHA-256 in the manifest (~43.87 GB).
BasicScheduler and ModelAttentionBackend are mapped to their upstream core source.
The graph preserves the supplied sampler, model, VAE and LoRA. Prompt and dimensions
are editable; selector defaults resolve to 1296 × 728; seeds are generated by the helper.
There is no negative prompt path. Source graph is preserved in the app's
`workflow-originals/minimax-h3-t2i.json`.

Offline parameter substitution, selective sync/check, provisioning tests and dry runs
pass. **Generation is not verified:** the supplied graph passes the sampled
`EmptyLatentImage` output to `LTXVSeparateAVLatent`, whose upstream implementation
expects two streams. Confirm that this particular MiniMax sampler produces a joint
AV latent before relying on it; if not, the graph needs an author-confirmed correction.
Do not assume native batching works through that separator. No model downloads,
Pod installation, helper restart or GPU test occurred. When a prepared Pod and live
validation are authorized, run `python3 provision.py --verify --workflow
minimax-h3-turbo-text-to-image` on the Pod, inspect its node schemas and model choices,
then submit one small image through the normal helper and verify its output and seed;
record failure and prompt ID without silently retrying. Installation, if needed, is
`python3 provision.py --install --workflow minimax-h3-turbo-text-to-image` on the Pod.

# Krea 2 Realism FP8 selective sync — 26 October 2026

Added `krea-2-realism-fp8.json` unchanged from the new app entry, ID
`28989ad1e1db4dc083cf9ec2678355a8`. It copies the existing Krea 2 Turbo graph
and swaps the diffusion file, changes eight steps to six, and gives output its
own prefix. Euler/simple, CFG 1, shared encoder/VAE, zeroed negative conditioning
and disabled optional Darkbrush/prompt-enhancement branches remain intact.
The new wrapper defaults to 1152 × 1792 and a natural-language photo prompt,
following the publisher's approximately 2MP/six-step recommendation.

One new pinned file:

- Destination: `models/diffusion_models/Krea2Realism_V1.safetensors`.
- Publisher: [RudySen/Krea2-Realism-Checkpoint](https://huggingface.co/RudySen/Krea2-Realism-Checkpoint/blob/0ee8fad5208edb4cd7efd9f1f3a253a37104557a/Krea2Realism_V1.safetensors).
- Revision: `0ee8fad5208edb4cd7efd9f1f3a253a37104557a`.
- SHA-256: `cc0d6a265cba48d9f4785ee00540695512816127f1d6de47d226a7aa15ca1787`.
- Size: 13,141,769,680 bytes; checked against publisher API metadata.

This selects the original FP8 release. W4A8 and INT8 ConvRot variants are not
added. No new core ownership declarations or custom nodes are needed. The new
workflow's four declared assets total ~19.11 GB; ~13.14 GB is additional when
the shared files are present. The library now has 14 workflows and 36 model
files (~272.43 GB). Prior workflow and dependency entries are unchanged.

Eight offline substitutions, graph/link review, selective preview/apply/check,
20 sync tests, 18 provisioning tests and selected/all install dry runs pass.
All 26 previous app/provision workflow files retain their hashes, and the new
snapshots match byte for byte. Publication, actual model installation and GPU
validation remain pending. No model payload downloaded or service restarted.

# LTX Video 2B distilled selective sync — 26 October 2026

Added `ltx-video-2b-0-9-8-distilled-image-to-video.json` from the app, ID
`f57f93030a584707b6884ff43164131f`, as an additional 18-node native workflow.
One eight-step Euler pass uses the published distilled sigma sequence and CFG 1
through BasicGuider. Defaults are 768 × 512, about 3 seconds / 24 FPS (73 frames),
image strength 0.8, and silent H.264 MP4. Upload, dimension, timing and silent
bridge handling use existing helper contracts without code changes.

Two new sources were checked against publisher API metadata and pinned:

| Destination | Revision | SHA-256 | Bytes |
| --- | --- | --- | ---: |
| `models/checkpoints/ltxv-2b-0.9.8-distilled.safetensors` | `8984fa25007f376c1a299016d0957a37a2f797bb` | `76aa8c4786af752fa6f951947129d5290c3c6c0b2fadcadea6b5e114ae2cad8f` | 6,340,744,492 |
| `models/text_encoders/t5xxl_fp8_e4m3fn_scaled.safetensors` | `934251d1e6168bcb45a069abc5bd5cdd5f8fea00` | `a498f0485dc9536735258018417c3fd7758dc3bccc0a645feaa472b34955557a` | 5,157,348,688 |

Publisher repositories are `Lightricks/LTX-Video` and
`Comfy-Org/stable-diffusion-3.5`. The checkpoint includes its video VAE; no
separate VAE, audio, upscaler or custom-node package is needed. All graph node
types already have reviewed core ownership declarations. This entry uses the
regular checkpoint and scaled FP8 T5 encoder with `CLIPLoader` type `ltxv`.
It is an authored single-pass graph, not an API export of the publisher's
multiscale custom-node example. That UI example and the 2B config are preserved
in the shared `examples/workflows/` folder for comparison.

The library now contains 13 workflows and 35 unique model files (~259.28 GB).
The new entry adds ~11.50 GB. All prior graph hashes and dependency entries are
unchanged. Six parameter substitution trials and focused new-graph checks pass,
including full 64-bit seeds, input routing, silent video adaptation, dimension
validation and the 8n+1 frame grid. Selective preview/apply/check, selected/all
install dry runs and 54 sync/provision/media/video-bridge logic tests pass.
One existing ASGI video endpoint test times out, including when run by itself
with its original LTX 2.3 fixture; it does not use the new graph. No helper code
was changed. Publication, Pod model installation and live GPU validation remain
pending; no model payload was downloaded and no service restarted.

# MOSS Base DMD selective sync — 26 October 2026

Added `moss-image-base-dmd-8-step.json` from the app with stable ID
`374aaa27a3e049908c8e4cc4328393b6`. Based on the existing MOSS SFT four-step
graph, this entry switches to MOSS Base BF16, lodestones' model-card-recommended
`lora.safetensors`, eight Euler/simple steps and its own output prefix. CFG 1,
LoRA strength 1, encoder/VAE, parameters, defaults and output wiring are retained.
Native MOSS supplies shift 5 and multiplier 1. The original SFT entry is unchanged.

Publisher API metadata verified these new exact files:

| Installed file | Revision | SHA-256 | Bytes |
| --- | --- | --- | ---: |
| `moss_image_base_bf16.safetensors` | `530a4c94f92c35ef6818b1b035a983fe9dcf5f54` | `cacd158728a1fb9e57c408a922b54752ec71fceb566b3821269927964e62b41f` | 10,164,655,808 |
| `moss_image_base_dmd_8step.safetensors` (source `lora.safetensors`) | `da05cb3b52899179e2bb5f7efe1058fefcbae21b` | `f0e6cd07f222dfaea798afe3b796e2c2995cadfd44ad56e02ca616f0467aec28` | 1,189,176,800 |

Sources: [Comfy-Org MOSS Base](https://huggingface.co/Comfy-Org/MOSS-Image/blob/530a4c94f92c35ef6818b1b035a983fe9dcf5f54/diffusion_models/moss_image_base_bf16.safetensors)
and [lodestones DMD adapter](https://huggingface.co/lodestones/MOSS-Image-Base-8-steps-dmd/blob/da05cb3b52899179e2bb5f7efe1058fefcbae21b/lora.safetensors).
The later DMD2 adapter and experimental data-space sampler are not selected.
ComfyUI native sampling and MOSS fused-qkv LoRA mapping were inspected in
`comfy/supported_models.py` and `comfy/lora.py` at revision
`cdf272f3514353aab04dc2d9fceef57a260dc156`; no new node ownership declarations
or custom packages are required.

The library now has 12 workflows and 33 unique models (~247.79 GB). The new
workflow's four dependencies total ~21.44 GB; only ~11.35 GB is additional when
the shared encoder/VAE are present. Previous model entries and dates are preserved.

Eight offline substitution trials, selective sync preview/apply/check, 20 sync
tests, 18 provisioning tests and selected install dry run passed. Existing
workflow hashes are unchanged. No model payload download, publication, Pod
installation/restart or GPU generation was performed. Live LoRA application,
runtime precision, memory and output quality checks remain pending.

# LTX single-stage selective sync — 26 October 2026

Added `ltx-2-3-distilled-fp8-single-stage-image-to-video.json` unchanged from the
app library, preserving ID `880ae5f372f74e6e857684d2f8e758e3` and the 37-node
graph. It uses one eight-step Euler/CFG-1 sampler at final resolution; no latent
upscaler, half-size stage or refinement sampler. Defaults are 512 square,
2 seconds and 25 FPS; source conditioning, audio and optional disabled Gemma
prompt enhancement remain. Both prior LTX workflows are retained.

The new entry shares three already-pinned models (about 39.61 GB): distilled
FP8 checkpoint, Gemma FP4 encoder and the disabled optional Gemma LoRA. It adds
no unique models, sources, node ownership mappings or custom-node packages.
The library now has 11 workflows, 31 unique models and the existing panorama
add-on. Original dependency declarations and verification dates are preserved.

Selective preview/apply/check, 20 sync tests, 18 provisioning tests, and both
selected/all-workflow installation dry runs passed. All 11 snapshots match the
app, and all ten prior library graphs retain their hashes. No model payloads downloaded, Pod services restarted or GPU jobs submitted.
Publication and actual model installation remain separate from this local sync.

# LTX distilled selective sync — 25 October 2026

Added `ltx-2-3-distilled-fp8-image-to-video.json` byte for byte from the local app
library, preserving ID `9aaad34009854cafa70f41435d11c560`, parameters, default
settings and the complete 50-node graph. The original LTX workflow and all eight
other snapshots/dependency declarations are retained. No pruning was requested.

The new workflow loads the official v1.0 distilled FP8 checkpoint directly;
it removes the distillation LoRA only from its own graph. Euler/CFG 1 uses the
official eight-step base and three-step refinement sigma schedules. Shared
Gemma FP4 encoding, audio/video VAEs, x2 latent upscaling, the disabled optional
Gemma enhancer and its LoRA, source image handling and output audio connection
are preserved. No new core-node mappings or custom packages are needed.

The single additional model is
`models/checkpoints/ltx-2.3-22b-distilled-fp8.safetensors`:

- Publisher: [Lightricks/LTX-2.3-fp8](https://huggingface.co/Lightricks/LTX-2.3-fp8/blob/91eda216f820e5ecb3d17dc9fe3b7cdaf56b587d/ltx-2.3-22b-distilled-fp8.safetensors).
- Revision: `91eda216f820e5ecb3d17dc9fe3b7cdaf56b587d`.
- SHA-256: `d9646b6f2d5c42d337b23671634c43bfeece6989644f51b4a3aa088465ccd3b2`.
- Exact size: 29,531,884,062 bytes, verified with publisher revision API metadata.

The library now has **10 workflows**, **31 unique models** (about **236.43 GB**)
and the existing panorama add-on package. The distilled workflow alone
references four model files totalling about 40.60 GB; existing valid shared files
are reused. Earlier verification dates and original workflow dependencies stay
unchanged.

Selective preview, apply and check passed; the selected install dry run resolves
all four models and existing core-node ownership. All 20 sync tests, 18
provisioning tests and the all-workflow install dry run passed. All ten snapshots
match the app; all nine prior snapshots and dependency entries are unchanged.
No model payloads downloaded,
Pod installation/restart or GPU generation performed. Git publication and Pod
installation are separate from this local repository sync.

# Workflow sync — 25 October 2026

Added `qwen-image-2-1-360-panorama.json` unchanged from the app: source-image input,
editable prompt and dimensions, positive-only `BasicGuider`, fixed eight-step
Euler sigma schedule, Turbo LoRA strength 1, and 2880 × 1440 defaults. The malformed
optional preview node from the original API export remains omitted; the saved
PNG path is intact. Other eight snapshots are unchanged. All nine match the app
byte for byte, with source hashes unchanged and no stale snapshots to prune.

The library references **30 unique model files** (about **206.90 GB**) and
**54 graph node types**, plus one explicitly requested native preview add-on.
Two new models add about 8.17 GB; the encoder and VAE are shared:

| Destination | Pinned publisher source | Exact bytes |
| --- | --- | ---: |
| `models/diffusion_models/qwen_image_2.1_int8_convrot.safetensors` | [Comfy-Org/Qwen-Image-2.1](https://huggingface.co/Comfy-Org/Qwen-Image-2.1/blob/0217efd1d9c9452e84f6448903d6e21bfa171ffd/diffusion_models/qwen_image_2.1_int8_convrot.safetensors) | 7,256,783,064 |
| `models/loras/qwen_image_2.1_turbo_lora_avg_rank_178_bf16.safetensors` | [Comfy-Org/Qwen-Image-2.1](https://huggingface.co/Comfy-Org/Qwen-Image-2.1/blob/0217efd1d9c9452e84f6448903d6e21bfa171ffd/loras/qwen_image_2.1_turbo_lora_avg_rank_178_bf16.safetensors) | 913,314,512 |

Publisher API metadata supplied full revisions, SHA-256 and exact sizes recorded
in the manifest. New source checks are dated 2026-10-25; earlier verification
dates are preserved. `BasicGuider` was verified in ComfyUI core source at
`7cebca52227c63b4180ceed448cbd7ad22903b6d`.

At the user's request, the workflow's explicit `custom_nodes` override includes
[nomadoor/ComfyUI-Panorama-Stickers](https://github.com/nomadoor/ComfyUI-Panorama-Stickers/tree/ef900eb1a0e5b4b104a562ba91ae744d5f22608c),
pinned to full commit `ef900eb1a0e5b4b104a562ba91ae744d5f22608c` (version 1.5.2).
Its entrypoint exports `PanoramaStickers`, `PanoramaCutout`, `PanoramaPreview` and
`PanoramaSeamPrep` and serves bundled assets from `web`. The reviewed repository
has no `requirements.txt` or pyproject dependency list; its Python nodes use
ComfyUI's NumPy/Pillow/Torch environment. PyAV is optional at import time for
video preview. The exact checkout includes the frontend; no npm build is added.

The add-on is for interactive viewing in native ComfyUI, not required by the
saved API generation graph. To view a result, connect **Load Image** to
**Panorama Preview** with coverage **360**. The local app still displays a flat
panorama. The per-workflow override keeps this user-requested viewer in future
pruning even though no API node references it. Installation and verification now
check that declared add-on classes register with ComfyUI, rather than accepting
only a successful checkout/stamp.

Validation passed: full sync/prune check, all-workflow install dry run, 18
provisioning tests (including a test that a missing explicit preview node fails
live verification), 20 sync tests and eight offline substitution trials. No
models or custom packages were installed, no Pod was changed, and no GPU or
interactive browser verification was performed during this local sync.

## Previous sync — LTX, 24 October 2026

Latest release added `ltx-2-3-image-to-video.json` from the app, with its stable
ID, wrapper, defaults, parameter markers and complete 51-node graph preserved.
All eight snapshots match the authoritative app byte for byte; no snapshots or
dependency declarations needed pruning. App source hashes are unchanged.
The resulting library has **28 unique models** (about **198.73 GB**) and
**53 node types**, with no custom-node repositories.

Five model sources were verified against publisher API metadata and pinned with
full revisions, exact byte sizes and SHA-256 in `dependencies.json`:

| Destination | Publisher source | Exact bytes |
| --- | --- | ---: |
| `models/checkpoints/ltx-2.3-22b-dev-fp8.safetensors` | [Lightricks/LTX-2.3-fp8](https://huggingface.co/Lightricks/LTX-2.3-fp8/blob/91eda216f820e5ecb3d17dc9fe3b7cdaf56b587d/ltx-2.3-22b-dev-fp8.safetensors) | 29,145,431,166 |
| `models/text_encoders/gemma_3_12B_it_fp4_mixed.safetensors` | [Comfy-Org/ltx-2](https://huggingface.co/Comfy-Org/ltx-2/blob/ccde4ba417d7900669fd56dd292a883cee11ff37/split_files/text_encoders/gemma_3_12B_it_fp4_mixed.safetensors) | 9,447,702,218 |
| `models/latent_upscale_models/ltx-2.3-spatial-upscaler-x2-1.1.safetensors` | [Lightricks/LTX-2.3](https://huggingface.co/Lightricks/LTX-2.3/blob/c1521179de480464f366a98a9d9b2acc4cc097b9/ltx-2.3-spatial-upscaler-x2-1.1.safetensors) | 995,743,560 |
| `models/loras/ltx_2.3_22b_distilled_1.1_lora_dynamic_fro09_avg_rank_111_bf16.safetensors` | [Comfy-Org/ltx-2.3](https://huggingface.co/Comfy-Org/ltx-2.3/blob/f20f3a54378001e5e6d642acc84719cc78addf4b/split_files/loras/ltx_2.3_22b_distilled_1.1_lora_dynamic_fro09_avg_rank_111_bf16.safetensors) | 2,741,024,390 |
| `models/loras/gemma-3-12b-it-abliterated_lora_rank64_bf16.safetensors` | [Comfy-Org/ltx-2](https://huggingface.co/Comfy-Org/ltx-2/blob/ccde4ba417d7900669fd56dd292a883cee11ff37/split_files/loras/gemma-3-12b-it-abliterated_lora_rank64_bf16.safetensors) | 628,203,616 |

LTX adds about 42.96 GB of unique models. The checkpoint is downloaded once even
though three loaders reference it. The disabled prompt-enhancement branch remains
included. No input image is treated as a downloadable model; `API_INPUT_IMAGE` is
supplied by the local app's image-upload flow at generation time.

Twenty-two additional core-node mappings were inspected at ComfyUI commit
`7cebca52227c63b4180ceed448cbd7ad22903b6d`. The manifest links each source file:
`nodes.py`, `nodes_lt.py`, `nodes_lt_audio.py`, `nodes_lt_upsampler.py`,
`nodes_hunyuan.py`, `nodes_post_processing.py`, `nodes_math.py`, `nodes_video.py`
and `nodes_textgen.py`. This verifies ownership, not a tested minimum runtime.
The provisioning scanner now recognizes node-specific text-encoder and latent
upscaler filenames, rejects unresolved or incorrect upscaler links, and checks
both loader dropdowns during live model verification. No core/runtime upgrade
was performed.

The video workflow retains both sampling stages, audio, x2 upscaling, LoRA
strengths, the disabled prompt enhancer and the image-conditioning switch.
Defaults are 1024-square final dimensions, 25 fps and approximately 10 seconds
(249 shared audio/video frames on the `8n+1` grid). Final dimensions use /64
steps; both noise stages and the optional enhancer use the app's generation seed.
The local helper supports the input image and video result; the image extension
bridge excludes video workflows. No live Pod/GPU generation or model payload
download was performed, so memory, kernels and image/video quality remain untested.

Release checks passed: full sync/prune check, all-workflow installation dry run,
17 provisioning tests (including two new LTX loader tests), 20 sync tests and
four offline LTX parameter-substitution trials. Earlier verification dates are
preserved; new model source checks are dated 2026-10-24.

## Earlier sync — MOSS, 24 October 2026

Latest sync added `moss-image-sft-4-step.json` unchanged from the app. The other
six snapshots were unchanged; no snapshot deletions or dependency pruning were
needed. All seven snapshots match the app byte for byte and source hashes are
unchanged. The library now has **23 unique models** (about **155.77 GB**) and
**31 node types**, with no custom-node repositories.

MOSS adds three pinned models with publisher SHA-256 and exact byte sizes:

| Asset | Publisher revision | Size |
| --- | --- | ---: |
| SFT BF16 checkpoint | [Comfy-Org/MOSS-Image](https://huggingface.co/Comfy-Org/MOSS-Image/blob/24147db865fcdc207270f844777587223fed8d6e/diffusion_models/moss_image_sft_bf16.safetensors) | 10,164,655,808 bytes |
| Qwen3.5 9B INT8 ConvRot encoder | [Comfy-Org/MOSS-Image](https://huggingface.co/Comfy-Org/MOSS-Image/blob/24147db865fcdc207270f844777587223fed8d6e/text_encoders/qwen3.5_9b_int8_convrot.safetensors) | 9,748,121,532 bytes |
| Four-step v2.0 LoRA | [akhaliq/MOSS-Image-SFT-4-steps](https://huggingface.co/akhaliq/MOSS-Image-SFT-4-steps/blob/2ded95c37a029360245926fe72e475e30039bbfb/moss_image_sft_4step_v2.0.safetensors) | 1,189,176,752 bytes |

Publisher API metadata supplied the pinned revisions, sizes and SHA-256 values
recorded in `dependencies.json`; no model payloads were downloaded. The encoder
selection is the Comfy-Org variant, not another publisher's identically named
file. MOSS reuses the existing `flux2-vae.safetensors` declaration. The graph's
LoRA strength 1, Euler/simple sampler, four steps, CFG 1 and defaults are unchanged.
The upstream [CLIP loader](https://github.com/Comfy-Org/ComfyUI/blob/master/comfy/sd.py)
was inspected for `moss_image` selection. Its node types already have reviewed core
mappings. These checks do not establish GPU, memory or runtime compatibility.

MOSS sync validation passed: full `--all --prune --check`, all-workflow provisioning
dry run, 20 sync tests and 15 provisioning tests. No Pod installation, live schema
checks or GPU generation were performed; earlier verification dates are preserved.

## Earlier sync — 24 October 2026

Applied `sync_provision.py --all --prune --apply` from the authoritative app
library. Added `ernie-image-turbo.json`, `qwen-image-2-1-turbo.json`, and
`z-image-turbo.json`; Qwen 2512, Krea 2 Turbo FP8 and Mage Flow Turbo were unchanged.
No snapshots or dependency entries needed pruning this time. All six destination
files match the app byte for byte, and app source hashes are unchanged.

The library now references **20 unique model files** (about **134.67 GB**) and
**31 node types**, with no custom-node repositories. Disabled branches remain
included, including the Qwen Image 2.1 prompt enhancer. Workflow IDs, defaults,
sampling settings and parameter markers were copied unchanged.

Ten model declarations were added with SHA-256 checksums and full pinned revisions
from publisher file pages in [Comfy-Org/ERNIE-Image](https://huggingface.co/Comfy-Org/ERNIE-Image),
[Comfy-Org/Qwen-Image-2.1](https://huggingface.co/Comfy-Org/Qwen-Image-2.1), and
[Comfy-Org/Z-Image-Turbo](https://huggingface.co/Comfy-Org/Z-Image-Turbo).
The manifest records each exact source page, revision, destination, checksum and
rounded publisher size; rounded sizes are informational. These new entries carry
the 2026-10-24 source-verification date; earlier verification dates are preserved.
No model payloads were downloaded.

Nine core-node mappings were reviewed in upstream ComfyUI source:
`StringReplace` in [nodes_string.py](https://github.com/Comfy-Org/ComfyUI/blob/master/comfy_extras/nodes_string.py),
`EmptyFlux2LatentImage` in [nodes_flux.py](https://github.com/Comfy-Org/ComfyUI/blob/master/comfy_extras/nodes_flux.py),
`TextEncodeQwenImage21` and `QwenImage21Cache` in
[nodes_qwen.py](https://github.com/Comfy-Org/ComfyUI/blob/master/comfy_extras/nodes_qwen.py),
and `ManualSigmas`, `KSamplerSelect`, `RandomNoise`, `SamplerCustomAdvanced` and
`CFGGuider` in [nodes_custom_sampler.py](https://github.com/Comfy-Org/ComfyUI/blob/master/comfy_extras/nodes_custom_sampler.py).
These mappings establish ownership, not runtime compatibility or a tested
minimum ComfyUI version. No runtime upgrade was performed.

Validation passed: full sync/prune check, all-workflow provisioning dry run,
20 sync tests and 15 provisioning tests. No Pod installation, live schema checks
or GPU generation were performed.

## Previous sync — 23 October 2026

Synced the current app library unchanged: `qwen-2512.json` (Qwen 2512),
`krea-2-turbo-fp8.json` (Krea 2 Turbo FP8), and `mage-flow-turbo.json`
(Mage Flow Turbo). Their stable workflow IDs and parameter defaults are preserved.
Chroma1 HD was removed from the app at the user's request and was not promoted.

Full-library sync now includes removal of workflows deleted from the app. This
run removed the four obsolete UUID-named snapshots from the historical audit,
including Qwen Turbo, Krea INT8, and older duplicate copies. It also removed the
unused `krea2_turbo_int8_convrot.safetensors` and
`Wuli-Qwen-Image-2512-Turbo-LoRA-2steps-V1.0-bf16.safetensors` model declarations,
the four obsolete per-workflow entries, and the unused `ResolutionSelector`
core-node mapping. Shared models and remaining graph/override references were
preserved.

The resulting **three snapshots** reference **10 unique model files** (about
**63.92 GB**) and **22 node types**, with no custom-node repositories. The full
`--all --prune --check` passes, app source hashes match their pre-sync values,
and manifest provenance notes/verification dates remain unchanged. These are
local repository removals, not model-file deletion or package uninstallation
on an existing Pod. The historical audit below records the removed library's
original state and sources.

Mage uses `mage_flow_turbo_int8_convrot.safetensors`,
`qwen3vl_4b_bf16.safetensors`, and `mage_flow_vae_bf16.safetensors` from
[Comfy-Org/Mage-Flow](https://huggingface.co/Comfy-Org/Mage-Flow/tree/6ff68fbf3c667325e961d551691b246791d5eec0).
Publisher API metadata supplied the exact byte sizes and SHA-256 checksums;
all three downloads are pinned to that revision in `dependencies.json`.
Its four-step Euler/simple sampler, CFG 1, original positive prompt, blank
negative prompt, 1024-square defaults and PNG output settings are preserved.
Custom dimensions should use multiples of 16, up to 8192 per dimension.

`TextEncodeMageFlowEdit` and `SaveImageAdvanced` were inspected in
[ComfyUI Mage nodes](https://github.com/Comfy-Org/ComfyUI/blob/d07dff4565ea9804277fff8cdfa0c817e08c3d44/comfy_extras/nodes_mage.py)
and [image nodes](https://github.com/Comfy-Org/ComfyUI/blob/d07dff4565ea9804277fff8cdfa0c817e08c3d44/comfy_extras/nodes_images.py).
This establishes source ownership, not a tested minimum runtime version.
The template must expose those nodes and the `mage` encoder family; no automatic
core upgrade is requested. The earlier model verification dates remain unchanged.
No model payload downloads, Pod installation, live schema checks or GPU inference
were performed during this sync.

## Historical audit — 22 October 2026

At the time of this historical audit, the four UUID-named JSON files were
unchanged snapshots copied from the separate `comfyui-api-poc` workflow library.
All four were inspected; these older snapshots have since been removed from the
current provisioning library. Each contains a named
library wrapper around an **API-format** graph, rather than UI `nodes`/`links`.
The original files were not modified. There are **9 unique model files** and
**21 unique node types**. No checkpoint, ControlNet, embedding, input image,
upscaler, or external custom-node repository is explicitly referenced.

| Discovered command name | Library file | Graph nodes | Model files | Approx. download |
| --- | --- | ---: | ---: | ---: |
| `qwen-2512-turbo` | `37625afe54d44ce18d1d448f0cfbd15f.json` | 11 | 4 | 32.39 GB |
| `qwen-2512` | `3b6da2434a25463084c06118dcd74bf5.json` | 19 | 4 | 31.73 GB |
| `imported-workflow` | `7dda5a7153ce42ab9ff9da464bcde99a.json` | 22 | 4 | 19.06 GB |
| `krea-2-turbo` | `93ff8dfe40cb45adb8672731aea68328.json` | 22 | 4 | 19.46 GB |

### Per-workflow models and settings

- **qwen-2512-turbo:** `qwen_image_2512_fp8_e4m3fn.safetensors`,
  `qwen_2.5_vl_7b_fp8_scaled.safetensors`, `qwen_image_vae.safetensors`, and
  `Wuli-Qwen-Image-2512-Turbo-LoRA-2steps-V1.0-bf16.safetensors`.
  Qwen Image encoder type, two sampling steps, CFG 1, 1328 × 1328 latent.
  Requires substitution of `API_POSITIVE_PROMPT` by the existing app.
- **qwen-2512:** same Qwen diffusion model, encoder and VAE; LoRA is
  `Qwen-Image-2512-Lightning-4steps-V1.0-fp32.safetensors` instead.
  Switch defaults enable the four-step LoRA, CFG 1. Requires prompt,
  width and height parameter substitution. Disabled branch uses 50 steps/CFG 4.
- **imported-workflow:** `krea2_turbo_fp8_scaled.safetensors`,
  `qwen3vl_4b_fp8_scaled.safetensors`, `qwen_image_vae.safetensors`,
  `krea2_darkbrush.safetensors`. Encoder type `krea2`, eight steps, CFG 1.
  Prompt-refinement and LoRA switches default off. Prompt and ratio are parameters.
- **krea-2-turbo:** same Krea encoder, VAE and LoRA, but diffusion model is
  **`krea2_turbo_int8_convrot.safetensors`**, a distinct quantization; it must not
  be replaced silently with FP8 or a similarly named third-party INT8 export.
  Switches default off, fixed square ratio; prompt and seed are parameters.

Every referenced branch is included, even if currently disabled; no graph pruning
or workflow rewriting is performed. Both Krea exports append
`muted minimalist sketch style` when the LoRA is enabled; the publisher currently
lists `monochrome ink wash style` for darkbrush. Review the trigger in a separate
workflow copy if using that branch; this audit leaves the export unchanged.

### Nodes and ownership

All workflows share `CLIPLoader`, `CLIPTextEncode`, `KSampler`,
`LoraLoaderModelOnly`, `SaveImage`, `UNETLoader`, `VAEDecode`, `VAELoader`.

- **qwen-2512-turbo** additionally uses `ConditioningZeroOut`,
  `EmptySD3LatentImage`, `ModelSamplingAuraFlow`.
- **qwen-2512** additionally uses `EmptySD3LatentImage`, `ModelSamplingAuraFlow`,
  `ComfySwitchNode`, `PrimitiveBoolean`, `PrimitiveFloat`, `PrimitiveInt`.
- **Both Krea graphs** additionally use `ComfySwitchNode`, `ConditioningZeroOut`,
  `EmptyLatentImage`, `PreviewAny`, `PrimitiveBoolean`, `PrimitiveStringMultiline`,
  `ResolutionSelector`, `StringConcatenate`, `TextGenerate`.

These map to recent [ComfyUI core](https://github.com/Comfy-Org/ComfyUI), including
[logic/switches](https://github.com/Comfy-Org/ComfyUI/blob/master/comfy_extras/nodes_logic.py),
[primitives](https://github.com/Comfy-Org/ComfyUI/blob/master/comfy_extras/nodes_primitive.py),
[strings](https://github.com/Comfy-Org/ComfyUI/blob/master/comfy_extras/nodes_string.py),
[resolution](https://github.com/Comfy-Org/ComfyUI/blob/master/comfy_extras/nodes_resolution.py),
and [text generation](https://github.com/Comfy-Org/ComfyUI/blob/master/comfy_extras/nodes_textgen.py).
Per-node source mappings are recorded in the manifest. Similar class/display names
in custom repositories do not establish a need to install those repositories.

### Verified download sources

Each file page published a download link, file-specific commit and SHA-256. The
manifest pins these selections and stores the checksum and destination. Rounded
sizes are informational; no exact byte sizes have been inferred from them.

| Asset | ComfyUI destination directory | Publisher/file |
| --- | --- | --- |
| Qwen 2512 FP8 diffusion | `models/diffusion_models/` | [Comfy-Org](https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/blob/main/split_files/diffusion_models/qwen_image_2512_fp8_e4m3fn.safetensors) |
| Qwen 2.5 VL FP8 encoder | `models/text_encoders/` | [Comfy-Org](https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/blob/main/split_files/text_encoders/qwen_2.5_vl_7b_fp8_scaled.safetensors) |
| Qwen Image VAE | `models/vae/` | [Comfy-Org](https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI/blob/main/split_files/vae/qwen_image_vae.safetensors) |
| Krea 2 Turbo FP8 | `models/diffusion_models/` | [Comfy-Org](https://huggingface.co/Comfy-Org/Krea-2/blob/main/diffusion_models/krea2_turbo_fp8_scaled.safetensors) |
| Krea 2 Turbo INT8 ConvRot | `models/diffusion_models/` | [Comfy-Org](https://huggingface.co/Comfy-Org/Krea-2/blob/main/diffusion_models/krea2_turbo_int8_convrot.safetensors) |
| Qwen3 VL 4B FP8 encoder | `models/text_encoders/` | [Comfy-Org](https://huggingface.co/Comfy-Org/Krea-2/blob/main/text_encoders/qwen3vl_4b_fp8_scaled.safetensors) |
| Krea darkbrush LoRA | `models/loras/` | [Comfy-Org](https://huggingface.co/Comfy-Org/Krea-2/blob/main/loras/krea2_darkbrush.safetensors) |
| Qwen Lightning four-step FP32 LoRA | `models/loras/` | [LightX2V](https://huggingface.co/lightx2v/Qwen-Image-2512-Lightning/blob/main/Qwen-Image-2512-Lightning-4steps-V1.0-fp32.safetensors) |
| Qwen Turbo two-step BF16 LoRA | `models/loras/` | [Wuli-Art](https://huggingface.co/Wuli-art/Qwen-Image-2512-Turbo-LoRA-2-Steps/blob/1ae1b55d7a66923d67499e1dc1d0b8bd72b0ec65/Wuli-Qwen-Image-2512-Turbo-LoRA-2steps-V1.0-bf16.safetensors) |

These are explicit publisher selections for reproducibility. The exports contain
filenames, not original download URLs or hashes, so they cannot prove that the
old Pod's bytes match these variants. Existing files must match the manifest's
checksum to pass verification. Sources were inspected through web retrieval;
shell access to Hugging Face was unavailable. No model payload was downloaded.

### Shared dependencies and remaining uncertainty

- Qwen Image VAE: all four graphs, downloaded once.
- Qwen 2512 FP8 diffusion + Qwen 2.5 encoder: both Qwen graphs.
- Qwen3 VL 4B encoder + darkbrush LoRA: both Krea graphs.
- All workflows together: approximately **66.40 GB** of unique model payloads.
- **No model URLs remain unresolved in the selected manifest.** Original asset
  provenance, a known-good template image/ComfyUI commit, Python/Torch/CUDA/kernel
  compatibility, and actual A5000 inference behavior remain unverified. No minimum
  ComfyUI version or known-good core commit is fabricated. Core is inherited from
  the template, so model pinning alone does not pin the complete runtime.
- Live verification checks registered node types, loader model choices and encoder
  families. A small real generation is still needed to establish compatibility,
  offloading behavior and memory usage with 24 GB VRAM.

Inspect again after adding/changing workflows. Unknown node ownership, dynamic
model selectors and unmapped assets are reported and block installation rather
than being skipped silently. UI widget-only exports need API re-export for
reliable provisioning.

# Qwen3 TTS Voice Design — 7 November 2026

The `qwen3-tts-voice-design` snapshot uses two editable text fields and the isolated runtime from `shinrali/ComfyUI-Qwen3-TTS` at `7ec281a883bee318d265a6555bd91d488242ec9b`. The eleven VoiceDesign model/tokenizer files are pinned to Qwen revision `5ecdb67327fd37bb2e042aab12ff7391903235d3`, totalling approximately 4.52 GB, with SHA-256 checksums in the manifest. The Base model is not needed for this workflow. Provisioning uses the Python interpreter running `provision.py` to locate CUDA Torch, so that interpreter must see the same CUDA Torch as ComfyUI. The installer and model declarations have offline coverage and a successful dry run; a clean-Pod install, generation and Prompt Fusion audio integration remain unverified.

# Kromoss OPD Priming INT8 DMD2 — 8 November 2026

Historical: this workflow was replaced on 9 November by the Kromoss BF16 11000
DMD2 workflow documented below.

The workflow uses `kromoss_int8_convrot_OPD-priming.safetensors` (5,413,698,958
bytes) and `8-steps-dmd2-lora.safetensors` (1,189,176,800 bytes), pinned to
publisher repository revision `0c5417ec89301cb82da9ee164f8ed696523910a9`.
Publisher API metadata supplied both full-file SHA-256 checksums. The encoder
and VAE are the existing MOSS dependencies. It copies the MOSS Base DMD graph,
using eight Euler/simple steps, CFG 1 and LoRA strength 1; negative conditioning
has no usual CFG effect at 1. The author's LoRA recommendation predates this
OPD-priming checkpoint. No model payloads, live installation or GPU generation
were verified.

# Kromoss BF16 11000 DMD2 and MOSS CFG — 9 November 2026

The replacement uses the Kromoss update-11000 BF16 checkpoint under the filename
`kromoss_bf16_11000.safetensors` and the Qwen3.5 W4A8 GPTQ encoder, with
publisher-pinned revisions and SHA-256 hashes. The graph retains DMD2 strength 1,
Comfy Kitchen attention and the user's CFG 2 / eight-step defaults. MOSS workflows
expose steps and CFG. Rapid MOSS uses CFGGuider with zeroed negative conditioning;
its previous BasicGuider was positive-only and CFG 1 remains its default. Other
CFG values and fresh-Pod inference are not GPU verified.

# NitroFusion2 INT8 2 Step — 8 November 2026

The two-step graph uses `nitrofusion2_int8_convrot.safetensors` from the
PedroMarinhoDev community conversion (6,175,283,776 bytes) and the original
ChenDY `nf2-dedistill-lora.safetensors` (381,553,336 bytes). Both revisions,
sizes and SHA-256 values are pinned from publisher API metadata. It shares the
Z-Image `qwen_3_4b.safetensors` text encoder and `ae.safetensors` VAE. Core
`KSamplerAdvanced` ownership was checked in ComfyUI. The first stage uses LoRA
strength 0.5, the second 0; both use shift 6 and Euler/simple, with two steps
split across the stages. The negative conditioning is zeroed. Model downloads,
installation, live ComfyUI schema and GPU generation have not been checked.

# Kroma Turbo OPD Amateur Upscale — 8 November 2026

The workflow uses the publisher's `kroma-v0.3.1-turbo-opd.safetensors`
(26,283,332,880 bytes), the mirrored `AmateurSlider-KREA2_v1.safetensors`
(6,696,848 bytes), the Comfy-Org Wan 2.1 VAE (253,815,318 bytes), and the
shared Krea Qwen encoder. Revisions, sizes and SHA-256 checksums are pinned from
publisher or mirror metadata. VAEEncode and ImageScaleBy are ComfyUI core nodes.
The running Pod advertises `res_multistep` and `beta` in KSampler; a fresh Pod's
sampler compatibility, model payloads and actual generation have not been tested.
# Mage Flow INT8 — 9 November 2026

The non-turbo `mage_flow_int8_convrot.safetensors` is pinned to Comfy-Org
revision `6ff68fbf3c667325e961d551691b246791d5eec0`, with a publisher-verified
SHA-256 and size of 4,159,146,848 bytes. The existing Mage Flow Turbo encoder
and VAE are shared. Both Mage workflows expose steps and CFG, preserving their
original defaults. No new Pod install or GPU generation was tested.
# Rapid MOSS SFT 8 Step — 9 November 2026

The previous four-step Rapid MOSS workflow has been replaced by a separate
eight-step lodestones data-space adapter using its pinned `lora.safetensors`,
`time_embedding.safetensors`, and `dataspace.safetensors` files. The adapter
supports one through eight network evaluations; default steps are eight and CFG
is one. The underlying SFT BF16 checkpoint, INT8 encoder, VAE, custom node and
output path remain shared. Live eight-step inference has not been verified.

# MiniMax H3 Image — Single Pass — 12 November 2026

The supplied graph uses the Comfy-Org BF16 image model, INT8 ConvRot encoder and image VAE, plus the akhaliq ComfyUI-format pDMD LoRA at strength 1. Publisher revisions, byte sizes and SHA-256 hashes are pinned in the manifest. Width and height default to 2048 and steps to 4. This is a single-pass graph; no detail pass is included. Core node ownership and offline substitution were checked. Fresh-Pod provisioning and this saved app graph have not been GPU tested.

# MiniMax H3 Image — Draft + Detail — 12 November 2026

This workflow uses the publisher’s pre-merged BF16 pDMD checkpoint (40,234,657,210 bytes), pinned with SHA-256 and revision. It shares the Qwen encoder and image VAE with the base-plus-LoRA workflow. Final dimensions default to 2048 square, with the draft derived at half size; use final dimensions divisible by 16 to preserve exact latent dimensions. Draft steps are editable and default to two; refinement remains at three steps and denoise 0.5. The draft save is removed in the app copy to support the single-output memory bridge; the original is retained separately. Fresh-Pod install and this adapted graph have not been GPU tested.

# MiniMax H3 Turbo 4 Step Image to Video — 12 November 2026

The graph uses the FL2VA INT8 ConvRot model, NVFP4 AWQ text encoder and FP16 video VAE already declared, plus the Comfy-Org FP32 audio VAE and LightX2V 4-step v1.0 768p ComfyUI LoRA. New files are pinned by publisher revision, size and SHA-256. Prompt, input image, dimensions and duration are editable; dimensions follow the model 32-pixel grid, and 24 FPS and 4 steps remain fixed. The source 2-second request snaps to 56 frames, approximately 2.33 seconds. Input first frames are stretched to the requested aspect ratio by the MiniMax node. Offline substitution and sync checks do not establish live GPU compatibility. The local video bridge only supports reviewed LTX graphs and does not currently support this MiniMax graph.

# SHARP Basic image to Gaussian splat — 18 November 2026

The optional `sharp-basic-image-to-gaussian-splat` snapshot takes an uploaded
image and produces a PLY through SHARP and GaussianPack. It has no text prompt.
It is hidden from the Artflow bridge until 3D output transport is implemented.
The model and both custom-node checkouts are pinned in `dependencies.json`.
The installer builds only the two reviewed comfy-env node environments; it
refuses to overwrite an existing unowned comfy-env workspace or a workspace with
other comfy-env packs. It requires 40 GB free before a first environment build.
The dependency installer also uses the shared ComfyUI Python for the packs' root
requirements; the heavy model runtimes are isolated. This setup is specific to
the tested Linux x86_64, Torch 2.10 CUDA 12.8 installation; other Pod templates
are not yet validated. The installer stores an ownership marker to permit retry.

A scoped build was exercised on a clean Runpod A5000 with 149 GB initially free;
a repeat build reused the workspace. The model checksum and required node
registrations passed. A separate ComfyUI execution with the bundled icon image
produced a 63 MB PLY. The full provisioner then completed against the prepared
Pod. Artflow transfer, persistent storage and VR rendering were not tested.

# InfiniSplat Image to Gaussian Splat

The supplied API graph is saved with an editable `API_SPLAT_COUNT`, default 500,000 (10,000–4,000,000, in steps of 10,000), and a starting image. InfiniSplat samples points during generation; the floater filter can reduce the final count. For Artflow, execution uses the pinned InfiniSplat worker in an isolated Python runtime and a RAM-only adapter that writes intermediate images, logs and PLY to `/dev/shm`, converts to SPZ and removes the temporary files. The saved ComfyUI graph remains unchanged apart from input markers.

The RGB model is pinned to `PLUS-WAVE/InfiniSplat` revision `455dc3f21f3b2ddba37df65443112882fc6016d2`, SHA-256 `d68a8c99109f06a264567766bd52d8d9ba81e51d044d0a966c3336160ea7007d`, 3,142,241,921 bytes. The node is pinned to `jKaarlehto/ComfyUI-InfiniSplat` commit `0722bc45e86b51f3fff2415ffc0c982fb0ffa5aa`; its installer pins upstream InfiniSplat commit `f41394a8930e72905d33928396fcac4574cd70a9`. The upstream installer has unpinned transitive Python dependencies. The original model and conversion were previously tested on the current Pod; the Artflow RAM adapter and fresh-Pod provisioning have not been GPU tested.

# MOSS Image SFT 30K standard and experimental CFG workflows — 21 November 2026

The existing MOSS Image SFT 4 Step workflow and the new MOSS Image SFT 30K 4 Step CFG Experimental workflow use the same SFT BF16 model, Qwen3.5 INT8 encoder, FLUX.2 VAE and 30K distillation LoRA. They retain editable 4, 6 and 8 step schedules using the creator's published manual sigma values. The standard graph uses a BasicGuider (CFG 1); the experimental graph uses CFGGuider with editable CFG (default 2) and a negative prompt. The creator trained the LoRA at CFG 1; higher CFG is experimental and costs a second model evaluation per step.

The ComfyUI LoRA is pinned to `lvladikov/MOSS-SFT-Distill-4step-LoRA` revision `8d211b763fa020facf0f4aa32d6effca965bf37d`, archive file `_archive/checkpoints/moss_sft_4step_rank_64_lora_chk00030000_comfyui.safetensors`, SHA-256 `b5b998f65b181169bd2fe6d0ee384a42bebffc1f2aa760b08323aea44497ad11`, 594,633,680 bytes. The local filename includes the checkpoint number so it can coexist with the prior 15K file. The creator's LoRA factor was measured on the BF16 base; this workflow retains the existing INT8 text encoder and full FLUX.2 VAE. The four-step switch was tested with the connected ComfyUI's CPU nodes. Full GPU generation and six-/eight-step switching have not been tested live.

# Qwen Image 2.1 Uncensored Omni Turbo — 22 November 2026

The supplied graph is preserved separately; the app and provisioning copies use the
ChatR BF16 Omni transformer and the 4-step Turbo LoRA released on 30 November
2026 at strength 1. The sampler uses Euler and a CFG-1 basic guider. The four
raw sigma points are 1, 0.75, 0.5 and 0.25, with a terminal zero appended after
the resolution-dependent shift.
The pinned ViggleTurboSigmas node calculates the Qwen Diffusers exponential shift
from latent dimensions with no terminal stretch. This is an independently sourced
scheduler node implementing the publisher's described schedule, not a published
ChatR workflow. The positive prompt and dimensions are editable; the negative
conditioning is unused at CFG 1. The submitted 1728-square default is retained.
The model and LoRA are pinned by full revision, size and SHA-256. The 4-step
LoRA pin uses the publisher's Git LFS pointer. Encoder and VAE are shared with
Qwen 2.1. Live installation and GPU inference for this variant are unverified.
Qwen Research license limits use to
non-commercial research and evaluation unless separately licensed.

# MiniMax H3 Image Q4 GGUF

The supplied six-step Euler/simple graph uses Abiray's Q4_K_M pruned image
model and Q3_K_M MiniMax text encoder with the existing MiniMax image VAE.
Prompt, width and height are editable; the 1 MP square selector resolves to
1024 × 1024. The conditioning node uses a 32-pixel dimension grid. CFG remains
1, negative conditioning is zeroed, and the supplied disabled prompt-enhancer
branch is retained. ComfyUI-GGUF uses the existing pinned package. The two
GGUF files are pinned with publisher revisions, SHA-256 and exact sizes; the
files and VAE were checksum-verified on the earlier pod. The supplied ComfyUI
graph completed there; the parameterised app snapshot and a fresh Pod
installation have not been GPU-tested.

# Ideogram 4.6 INT8

The text-to-image graph uses the publisher's INT8 ConvRot transformer and BF16
Magic Prompt LoRA. Both files are gated and pinned by revision, size and SHA-256
from authenticated Hugging Face metadata. The existing shared Qwen3-VL 8B INT8
encoder and FLUX.2 VAE match the publisher template's files by SHA-256.

ComfyUI 0.48.0 registers `Ideogram4Scheduler`, `Ideogram46MagicPrompt` and the
`ideogram4` CLIP type. The source selector's 1 MP portrait setting resolves to
832 × 1248. Artflow's width and height feed the latent, scheduler and Magic
Prompt branch together. The scheduler accepts lengths from 256 to 8192 on a
16-pixel grid. The supplied 12-step Euler schedule, basic guider and disabled
Magic Prompt setting are preserved. Live model installation and inference have
not been tested.

# Realism Engine Ideogram 4.6 V1

The separate workflow applies RazzzHF's Realism Engine V1 LoRA through the
core `LoraLoaderModelOnly` node, with strength 1.0 feeding the basic guider.
It shares the base Ideogram 4.6 INT8 dependencies and uses 12 Euler steps at
832 × 1248 by default. Magic Prompt defaults to off. The prompt, width and
height are editable in Artflow.

The [publisher's LoRA](https://huggingface.co/RazzzHF/Realism_Engine_Ideogram_4.6/blob/470ac555b1da5d78f12fef2cd6661360f75a9f42/Realism_Engine_Ideogram_4_6_V1.safetensors)
is 1,123,105,192 bytes. The pinned file metadata matches the SHA-256 verified
when installing the LoRA on the current Pod. GPU execution of the combined
INT8 and LoRA graph has not been verified.

# Juggernaut Moss Turbo — 25 November 2026

The supplied graph uses Juggernaut Moss V1 INT8, its DMD2 LoRA at strength 1,
the MOSS Qwen3.5 INT8 encoder and the small FLUX.2 VAE. Publisher revisions,
file sizes and SHA-256 values are pinned in the manifest. All four files were
checksum-verified on the current Pod. Prompt, negative prompt, dimensions, steps
and CFG are editable. Defaults preserve the supplied 1152 × 896, eight Euler ancestral /
simple steps and CFG 2. At CFG 2 the negative prompt can affect generation. The
publisher recommends six steps and CFG 1 for the beta LoRA; the supplied settings
are retained. The saved workflow and fresh-Pod provisioning have not been GPU tested.

### Shared Qwen Image 2.1 image guidance

Five Qwen 2.1 workflows support text-to-image, character reference, mannequin
and pose photo in Artflow. The former Fisher entries retain their IDs and
samplers as Qwen Image 2.1 Base 25 Step and Viggle Turbo 6 Step. Each workflow
includes [VNCCS PoseStudio V1.1](https://huggingface.co/MIUProject/VNCCS_PoseStudio_QI2.1)
as an optional model dependency. Mannequin mode inserts it at strength 1 before
the existing model acceleration/cache chain and uses the
[Fisher Free Pose](https://github.com/Nuos/wf-ComfyUI-Fisher-Pose/tree/ab9d3b2c7ba2aac311a12a45dd73e246ac4d3711)
two-image order and instructions. Pose photo uses native two-image encoding
and character reference uses one image. Base and Viggle retain the BF16 vision
encoder and INT8 base, plus the existing Viggle runtime and schedule for six
steps. Turbo INT8, FP8 and Omni retain their respective encoders and samplers.
Pose accuracy on the newly enabled checkpoints requires live testing.

### Optional MOSS photo references

Artflow can switch an existing MOSS job to [Moss-Image-Edit](https://huggingface.co/chinoll/Moss-Image-Edit) with one to four photos. Provision the rank-64 BF16 adapter from the pinned Comfy-Org revision as an extra model alongside the pose and depth adapters. The helper selects just one of these adapters per request. The [native ComfyUI template](https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_moss_image_edit.json) uses the Moss-Image-Edit encoding format and a 16-pixel resolution step. Artflow shares approximately one megapixel between reference images, preserves their individual aspect ratios and keeps the workflow's output size and sampler. The 30-step SFT graph is the baseline. Accelerated and fine-tuned variants need visual testing.

"""Frames to H.264 with Blender's own encoder. blender -b --factory-startup -P encode.py -- <folder of frames> <out.mp4> <width> <CRF name> <first> <last>"""
import bpy, sys, os
D, OUT, W, Q, A, B = sys.argv[sys.argv.index("--") + 1:]; W = int(W); A = int(A); B = int(B); H = round(W * 9 / 16 / 2) * 2
sc = bpy.context.scene; r = sc.render; sc.sequence_editor_create(); S = sc.sequence_editor; box = S.strips if hasattr(S, "strips") else S.sequences
F = sorted(f for f in os.listdir(D) if f.endswith((".png", ".jpg")) and A <= int(f[:4]) <= B)
s = box.new_image("f", os.path.join(D, F[0]), 1, 1)
for f in F[1:]: s.elements.append(f)
im = bpy.data.images.load(os.path.join(D, F[0])); k = W / im.size[0]; s.transform.scale_x = s.transform.scale_y = k; s.transform.filter = "CUBIC_MITCHELL"
sc.frame_start = 1; sc.frame_end = len(F); r.fps = 24; r.resolution_x = W; r.resolution_y = H; r.resolution_percentage = 100; r.use_sequencer = True
sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"; sc.sequencer_colorspace_settings.name = "sRGB"
if hasattr(r.image_settings, "media_type"): r.image_settings.media_type = "VIDEO"
r.image_settings.file_format = "FFMPEG"; f = r.ffmpeg; f.format = "MPEG4"; f.codec = "H264"; f.constant_rate_factor = Q; f.ffmpeg_preset = "BEST"; f.gopsize = 48; f.audio_codec = "NONE"; f.use_max_b_frames = True; f.max_b_frames = 2
r.filepath = OUT; r.use_file_extension = False; bpy.ops.render.render(animation=True); print("SIZE", len(F), "frames", round(os.path.getsize(OUT) / 1024), "KB")

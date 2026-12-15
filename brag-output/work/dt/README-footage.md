# Footage slots (for Runway clips)

The video has three footage slots. Until a clip is added, each slot shows a soft animated stand-in. The lower-third title and the floating DoubleTick UI card stay on top of whatever fills the slot.

| Slot | Where | Length | Shot to generate (Runway prompt) |
|---|---|---|---|
| **F1** | Scene 1, The problem (0:03–0:15.7) | 12.7s (one 10s clip is fine; the last frame holds) | Cinematic medium shot, Indian customer-support manager in her 30s at an office desk at dusk, warm amber window light, her phone on the desk buzzing nonstop with notifications, she rubs her temple, stressed. Shallow depth of field, slow push-in, 35mm, muted warm tones. Keep the right third of the frame calm and uncluttered (a UI card sits there). |
| **F2** | Scene 4, AI agents (0:43.5–0:48.7) | 5.2s (one 5s clip) | Bright modern office, daylight, a support agent glances at a laptop and smiles with relief as a reply sends itself; a business customer in another setting reads a WhatsApp reply on his phone and nods. Soft, airy, clean whites and soft greens, slow dolly. Right third of the frame clean. |
| **F3** | Scene 6, Voice of the customer (1:09.9–1:22.4) | 12.5s (10s clip, last frame holds) | Glass-walled meeting room, a business head and two managers reviewing a dashboard on a large screen, cool blue-grey daylight, city skyline behind, confident and focused. Slow lateral camera move, cinematic, shallow depth of field. Right half of the frame uncluttered. |

Keep the subject on the left half of the frame. The title sits bottom-left and the UI card top-right, so frame the shot with that in mind.

## Add a clip and re-render
```bash
cd brag-output/work/dt
./add-footage.sh F1 ~/Downloads/f1.mp4
node render.mjs
printf "file seg0.mp4\nfile seg1.mp4\nfile seg2.mp4\nfile seg3.mp4\n" > list.txt
ffmpeg -y -f concat -safe 0 -i list.txt -i audio.flac -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart ../../doubletick-platinum.mp4
```

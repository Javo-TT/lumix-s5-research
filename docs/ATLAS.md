# DC-S5 V2.9 research atlas

Generated from [the public index](../data/atlas.json). See [methods and limits](METHODS.md) for what each label means.

- [F24 · Boot and dispatch](#f24)
- [F25 · Services and interrupts](#f25)
- [F26 · Interprocessor messaging](#f26)
- [F27 · Controls and user interface](#f27)
- [F28 · Photo playback](#f28)
- [F29 · Shutter readiness](#f29)
- [F30 · Frame ownership](#f30)
- [F31 · Remote preview layout](#f31)
- [F32 · Photo Styles and grain](#f32)
- [F33 · Still image outputs](#f33)
- [F34 · Movie recording](#f34)
- [F35 · Storage lifecycle](#f35)
- [F36 · Companion connectivity](#f36)
- [F37 · Power and resume](#f37)

## F24

**Boot and dispatch** · Replay · E0066 / E0075 / E0082

### Where does stock execution begin to schedule work?

QEMU reaches the memory-management handoff in loader three. A separate Unicorn replay runs a setup worker before task 1 and reaches the idle loop.

**Control.** A replay that starts at task setup selects task 1 directly. The entry point changes what you see first.

**Open question.** A continuous power-on sequence across the cores remains unverified. Trace the boundary between the two runs.

## F25

**Services and interrupts** · Replay · E0074 / E0229

### What must finish before the secondary processors start?

A startup pass makes 1,783 service registrations before processor release in the observed run.

**Control.** Simulated failure at the first or the last registration prevents release. Both ends of the list matter.

**Open question.** Which of the 287 task entries complete I/O jobs, and which only relay replies?

## F26

**Interprocessor messaging** · Replay · E0122 / E0124 / E0125

### Why does the interface wait during a screen change?

With a modeled peer and a matching channel identity, the link exchanges a request and reply. The UI can commit screen 2.

**Control.** Under the earlier fixture the second request stalls. Several modeled inputs change together, so no single cause has been established.

**Open question.** Follow the real peer through startup and mounting. The reply in this replay comes from a stand-in.

## F27

**Controls and user interface** · Replay · E0115 / E0129 / E0131 / E0140 / E0149

### Does pressing PLAY always mean playback?

In a configured state, PLAY selects screen 2. Recorded vector graphics operations describe a separate user interface layer over the picture.

**Control.** During initial setup a prompt consumes the input instead. Asking for a screen directly tests drawing without testing button routing.

**Open question.** Which view changes can be reproduced solely by normal controls? Verify color order separately from layout.

## F28

**Photo playback** · Replay · E0152 / E0156 / E0200 / E0229 / E0232

### How far can the original software take a photograph?

Stock file handling reads 591,951 bytes from a modeled card. Host decoding and scaling produce a 960 × 640 picture plane. Two pre-PLAY restores repeat the recorded reads.

**Control.** A formatted empty card yields message 8 and no picture. Both cards remain unchanged. A drawing made after the picture tick changes a reconstruction if included.

**Open question.** Measure the difference between the reconstructed composite and actual display output. Check overlay timing independently of picture identity.

## F29

**Shutter readiness** · Replay · E0132 / E0201 / E0211

### Does the shutter event actually start a capture?

A half-press reaches its handler. During the recorded window the camera logic remains in an unready state.

**Control.** Releasing at two different times changes the release timeline while the UI remains unchanged. Neither run establishes a shot.

**Open question.** Identify the naturally occurring readiness transition and distinguish a successful request from a cancelled one.

## F30

**Frame ownership** · Replay · E0202 / E0212

### When can an imaging buffer be reused?

With three occupied queue entries, a new submission uses the fourth slot. The job identity survives the observed handoff.

**Control.** Reading an unoccupied slot leaves the output untouched. A separate host plane round trip tests the model only.

**Open question.** Find a matching completion and the first subsequent reuse of the same buffer. Account for dropped jobs.

## F31

**Remote preview layout** · Replay · E0159 / E0164

### Is an image format selector enough to decode a preview?

At 640 × 480, two modes produce selector 3 with byte strides of 640/320 and 1280/1280. Stride measures the distance between row starts.

**Control.** Two other observations preserve strides while changing selector. On a padded 320-pixel row the pitch is 384 bytes.

**Open question.** Establish plane order, range, transfer and frame continuity for each mode before comparing color.

## F32

**Photo Styles and grain** · Replay · E0013 / E0015 / E0165

### Does a stored grain level imply visible grain?

Style-dependent settings feed a still-image job. The level and the enable decision travel separately.

**Control.** Keeping the level at 5 while changing style or submode can change the enable state. A calibrated still alone cannot establish preview color.

**Open question.** Compare matched outputs for stills, monitoring and recording. A job parameter alone cannot establish a pixel effect.

## F33

**Still image outputs** · Archive · E0203 / E0213 / E0232

### Which part of the photograph carries its identity?

An archived multi-picture JPEG contains a 6000 × 4000 primary image with camera metadata and a 1620 × 1080 secondary image with much less metadata.

**Control.** The truncated copy fails decoding. Seven RAW examples came from different captures, so the set cannot establish a paired RAW result.

**Open question.** Track main image, thumbnail, metadata and RAW completion for one shot. Corrupt input is a separate test from cancelling capture.

## F34

**Movie recording** · Static · E0204 / E0214

### How many recording choices are actually declared?

Two menu lists each give the same ordered set of 44 recording choices, split into 31 MOV and 13 MP4 declarations.

**Control.** Counting both copies would double-count the choices. A synthetic stream checker can reject missing metadata without proving a real mode works.

**Open question.** Trace a single selected mode through timing, encoder, audio, multiplexing, writing and clean stop.

## F35

**Storage lifecycle** · Replay · E0147 / E0205 / E0214 / E0229 / E0232

### Can a failed read look like an empty card?

Absent, present-only and mounted-empty cases give different messages. Damaged file data can prevent display even after successful reads.

**Control.** A broken allocation chain returns no bytes. An intact chain pointing to zeroed data supplies bytes. Neither produces a picture in the observed window.

**Open question.** Observe full-volume behavior, interruption and file finalization separately. A fixture size limit does not simulate a full stock volume.

## F36

**Companion connectivity** · Static · E0034 / E0194

### What is known about the camera and companion boundary?

V2.8 and V2.9 have identical device trees. Of 23 files in the WLAN comparison, 19 have matching hashes and four differ. A separate Nova host prototype supports local preview sessions.

**Control.** Local disconnect, revocation and restart checks exercise the prototype only. They give no evidence of an active camera radio.

**Open question.** Document which supported app operations survive a normal reconnect on a physical camera.

## F37

**Power and resume** · Replay · E0083 / E0084 / E0206 / E0228

### Does startup prove that a camera can resume?

A modeled power request refreshes eight data slots and returns to idle. A separate sleep trace reaches the memory sleep path.

**Control.** A fresh reset reaches a different wait path. Matching a final idle state cannot establish whether the earlier session survived.

**Open question.** Distinguish cold boot, suspend, wake, charge and shutdown using preserved state and independent observations.

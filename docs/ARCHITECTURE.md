# A working map of the DC-S5

A camera has several kinds of work running at once. The UI can switch to playback while the card still has no picture ready. A job can sit in a queue while the application waits for a reply. This map separates those moments.

```mermaid
flowchart TD
    Boot[Startup and memory setup] --> Services[Tasks and services]
    Services --> UI[Controls and UI state]
    Services --> Peer[Peer and application messaging]
    UI --> Play[Playback request]
    Play --> Files[Filesystem and photo catalogue]
    Files --> Read[JPEG reads]
    Read --> Model[Modeled decoder and scaler]
    Model --> Frame[Picture plane]
    UI --> Draw[Recorded GUI drawing]
    Draw --> Host[Host reconstruction]
    Frame --> Host
    UI -.-> Shot[Capture readiness]
    Shot -.-> Imaging[Sensor and processing jobs]
    Imaging -.-> Still[JPEG / RAW / metadata]
    Imaging -.-> Video[Encoder / audio / mux]
    Imaging -.-> Remote[Remote preview]
    Remote -.-> Peer
```

Solid arrows summarize relationships seen across separate experiments, including models. Dotted arrows identify connections requiring more evidence. No single execution traverses this whole diagram.

## Startup and the two emulators

QEMU follows early boot through a memory-management milestone. A separate Unicorn experiment begins farther along the startup path and observes scheduling, waits and postboot loading. These experiments use different starting conditions. A gap remains between them. The real-time tasks and application-side software also communicate through modeled peer responses. A synthetic reply does not demonstrate a running application OS.

See [boot](ATLAS.md#f24), [services](ATLAS.md#f25), [messaging](ATLAS.md#f26) and [power](ATLAS.md#f37).

## From input to a visible image

The current setup state helps decide which handler receives a button event. The playback experiment takes the path from an accepted PLAY input through the catalogue to the two file returns. The graphics trace describes drawing operations on a separate layer. Our reconstruction combines these layers on the host. See the [paired card experiment](PLAYBACK.md).

## From shutter to saved image

The half-press reaches a stock handler. The observed replay does not yet progress naturally to accepted capture. Other runs can examine descriptors and queues with supplied inputs. To connect them, a single frame must retain an identity from capture through processing, completion and release. A still photo and a movie each have their own completion conditions.

See [capture readiness](ATLAS.md#f29), [frame ownership](ATLAS.md#f30), [stills](ATLAS.md#f33), [recording](ATLAS.md#f34) and [storage](ATLAS.md#f35).

## Where Nova fits

A separate ARM guest in the local lab demonstrated photo browsing, look previews, deterministic grain and preset recovery. Another host experiment exercised a preview-only companion app over loopback. Neither experiment ran Nova on an S5. How these ideas relate to real output is the subject of [the color study](COLOR.md) and [the companion chapter](ATLAS.md#f36).

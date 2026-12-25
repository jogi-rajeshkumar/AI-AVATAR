# The evolution of my AI avatars

**Rajesh Kumar Jogi** · Personal research · December 2026

Say **“now”** and then **“boy.”** In *now*, your lips round towards the end. In *boy*, they start rounded and spread. A mouth that simply opens wider when the audio gets louder misses that difference.

I started with a still portrait and built a browser-based 3D avatar that can answer questions, speak and stop mid-sentence. Two questions guided my work. **Can the face follow the sounds of speech? And can a visitor check what the avatar says?**

## From a portrait to a moving character

![Ava beside a scripted answer about reception opening hours, with a waveform under the portrait](assets/ai-avatar/ava.png)

*Ava, my first prototype. The waveform moved while the generated portrait stayed still.*

I built **Garden**, a small robot in Three.js, to see how much I could communicate with a head tilt, a mouth and one raised hand. Interrupting a reply gave me a simple test. When the voice stopped, the jaw and arm needed to settle too.

| Listening | Speaking | Suggesting staff help |
| :---: | :---: | :---: |
| ![Garden tilts its head towards the visitor](assets/ai-avatar/garden-listening.png) | ![Garden raises one hand while speaking](assets/ai-avatar/garden-speaking.png) | ![Garden lowers its arm and changes its expression](assets/ai-avatar/garden-referral.png) |

## Teaching a 3D face to speak

Moving the camera closer made the mouth easier to study. It also exposed gaps between the lips, rigid hairlines and teeth that looked like a single white strip. I kept the voice and presenter settings separate from the face so I could change the model without losing the settings.

| Portrait · Study 7 | Studio · Study 13 | Detailed · Study 26 |
| :---: | :---: | :---: |
| <img src="assets/ai-avatar/sophia.png" width="290" alt="Sophia speaking, with tied-back hair and a pinstriped jacket"><br>Sophia | <img src="assets/ai-avatar/olivia.png" width="290" alt="Olivia speaking, with longer hair and visible upper teeth"><br>Olivia | <img src="assets/ai-avatar/mia.png" width="290" alt="Mia speaking, with a short bob and a raised brow"><br>Mia |
| <img src="assets/ai-avatar/daniel.png" width="290" alt="Daniel turning his head with his jaw open"><br>Daniel | <img src="assets/ai-avatar/ryan.png" width="290" alt="Ryan speaking with his upper incisors visible"><br>Ryan | <img src="assets/ai-avatar/leo.png" width="290" alt="Leo speaking in close-up with a small gap between his teeth"><br>Leo |

*Speaking frames from three of my 26 visual studies. The poses, lighting and framing vary, so these images document the iterations. They cannot establish which face people find most convincing.*

I expanded the facial rig from **73 to 85 controls**, including 14 speech shapes called *visemes*. Separate controls let me press the lips together for **M**, bring the lower lip towards the upper teeth for **F** and **V**, and move the tongue without opening the jaw further.

I use PocketSphinx to locate individual sounds in the audio, then blend neighbouring mouth shapes against the browser’s playback clock. If alignment is unavailable, the waveform drives the jaw. I tested the opposite movements in *now* and *boy* against that clock. Whether viewers perceive the timing as natural is still an open question.

## How the avatar checks an answer

Visitors can type a question or review a local Whisper transcript before sending it. MiniLM finds a passage in the selected guide. My code checks whether the passage supports an answer. It can return a direct quote, check a short rewrite by Qwen or suggest asking a person. The visitor can inspect the original passage.

<details>
<summary>See two examples from the prototype</summary>

| A supported answer | A request that needs staff |
| :---: | :---: |
| <img src="assets/ai-avatar/source-check.png" width="320" alt="The answer about bringing a dog includes the original visitor guide line allowing dogs on the outdoor terrace"> | <img src="assets/ai-avatar/staff-request.png" width="320" alt="The robot suggests staff assistance when asked to book a visit"> |

The staff prompt makes no booking and does not connect the visitor to a person.

</details>

### A citation that looked right

One of my synthetic guides said **“The orchid observatory opens at 9 am.”** When I asked **“What time does the orchid wagon open?”**, the avatar answered **“The orchid wagon opens at 9 am.”** It had carried the right time over to the wrong place.

I changed the check for time questions to require all meaningful words in the subject’s name. On replay, the avatar said the guide lacked that detail.

| Test on the same 200 questions | First pass | After the change |
| --- | ---: | ---: |
| Correct answers with matching citations | 100 / 100 | 100 / 100 |
| Correctly declined unsupported questions | 95 / 100 | 100 / 100 |

The questions used recurring templates. The replay confirms the fix on these examples. Performance on unfamiliar questions remains untested here. [Inspect all 200 questions and both replies](assets/ai-avatar/data/questions.csv).

## How long until the avatar speaks?

On 24 December 2026, I ran the same 108 synthetic voice prompts twice on a Mac. Each run used four fresh browser and server sessions of 27 turns. In the latest run, **55 of 108** replies started in under a second. All four cold starts missed that target.

![Voice onset by turn. The earlier sessions had 24, 25, 24 and 24 turns under one second. The latest sessions had 19, 7, 15 and 14.](assets/ai-avatar/voice-onset.svg)

| Time to first sound | Earlier run | Latest run |
| --- | ---: | ---: |
| Under one second | 97 / 108 | 55 / 108 |
| Median | 502 ms | 980 ms |
| 95th percentile | 2,599 ms | 4,322 ms |
| Slowest turn | 3,177 ms | 9,230 ms |

The latest run was slower. System load also changed, so I can’t isolate the cause. **102 replies** matched the source and expected fact. The other **six** suggested staff help after transcription errors. In one case, “Where can I leave my **coat**?” became “Where can I leave my **code**?”

<details>
<summary>Measurement method and limitations</summary>

I timed each turn from submission of the synthetic recording to estimated playback onset in muted Chrome. This excludes startup, recording, manual transcript review and physical speaker output. Both runs used direct passages and staff prompts with local Kokoro speech synthesis. I disabled rewriting for these runs.

In the latest run, none of the 297 scheduled audio joins had a gap over 10 ms. The median absolute difference between the first jaw movement and estimated audio onset was 45 ms. This measures when movement starts. It cannot tell me whether the lips close on the correct sound later in the sentence.

I defined onset as the first 10 ms audio block above −40 dB RMS and jaw movement as the first frame with a jaw opening value above 0.035 in the first audio buffer.

[Inspect the 216 voice trials](assets/ai-avatar/data/voice.csv) · [Review the calculation script](assets/ai-avatar/data/verify.py)

To recalculate the tables from the included CSV files, run `python3 assets/ai-avatar/data/verify.py` from the repository root. The script uses only the Python standard library. It summarises the recorded trials without running the models again.

</details>

## What I want to test next

I want to record the same phrases on a phone and a desktop, then match visible lip contact to the recorded sound. I’ll keep the voice, camera and lighting fixed and ask viewers to compare clips without seeing the version names. I also want to test the answer checks on questions written independently of my templates.

---

I designed the interaction, adapted the character rigs, implemented the speech controls and ran the tests. [Character, scan and lighting credits](assets/ai-avatar/credits.md)

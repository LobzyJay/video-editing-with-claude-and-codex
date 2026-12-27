# Sources

**[Ade]** rules come from Ade's own jobs, read from the project files and, once chat search was on, the original editing chats: three films for a real estate client in December 2026 (an interview film with a news presenter section, a vertical website film, a 3D investor film) and a restaurant giveaway ad, through their lessons logs, voiceover notes and edit notes. Client names, prices and claims are left out on purpose.

**[Research]** rules come from these pages, read on 24 December 2026:

| Topic | Source |
|---|---|
| Stabilisation | vid.stab README, https://github.com/georgmartius/vid.stab |
| Video matting | Robust Video Matting inference docs, https://cdn.jsdelivr.net/gh/peterl1n/robustvideomatting@master/documentation/inference.md |
| Matting libraries compared | "The Background Removal Library Landscape", https://ice-ice-bear.github.io/posts/2026-04-13-matting-libraries |
| Chroma key | FFmpeg Cookbook, chromakey, https://ffmpeg-cookbook.com/en/articles/chromakey-filter/ |
| LUTs with FFmpeg | Jeff Geerling, https://www.jeffgeerling.com/blog/2026/apply-lut-color-grade-with-ffmpeg/ |
| Measured grading and shot matching | color-grade-ai skill, https://cdn.jsdelivr.net/gh/isaacrowntree/color-grade-ai@main/SKILL.md |
| Scaling and colour accuracy | ASWF Encoding Guidelines, https://academysoftwarefoundation.github.io/EncodingGuidelines/EncodeSwsScale.html |
| Scene detection | PySceneDetect, https://www.scenedetect.com/features |
| Motion graphics skills | Remotion agent skills, https://www.remotion.dev/docs/ai/skills |
| Project layout for agent video work | Claude Code Video Toolkit, https://kapildevv.github.io/-claude-code-video-toolkit/ |
| Envato licences per project | https://help.elements.envato.com/hc/en-us/articles/360000621763-Create-a-new-license |
| Envato licence summary | https://help.elements.envato.com/hc/en-us/articles/360000629206-Full-License-Wording |
| Envato licence FAQ (broadcast, YouTube, clients) | https://help.elements.envato.com/hc/en-us/articles/360000629346 |
| AudioJungle music licences | https://audiojungle.net/licenses/music |

**[Crew]** rules are adapted from the Film Crew prompt cards (Motion Design Director, Storyboard Artist, Cinematographer, 3D Motion Designer, Kinetic Type Designer, Film Editor), an independent fan-made set by 4rblaber on X, read on 27 December 2026. They are not Anthropic's prompts. The checks are rewritten in this kit's voice; the cards' sample film and wording are not copied.

Code-built video tools (HyperFrames, Remotion, Motion Canvas, Revideo, Manim, Cinetic Studio, Spark) were checked on 27 December 2026; see `../../code-built-video/references/sources.md`.

Other agent skills looked at for ideas (most only plan or wrap FFmpeg): the HeyGen video-edit skill and the Digital Samba video toolkit on skills.sh. Nothing in them changed these rules.

Auto-Editor's `--margin` usage is from its documentation as generally known; check `auto-editor --help` on the installed version.

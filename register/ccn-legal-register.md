# CCN Intellectual Property and Legal Register

*Computational Classnotes · Opened 29 November 2026, 16:00 · Last updated 22 December 2026, 15:58 · By Dara O Shayda and Hikari Noor Hoshino (星野ヌール) · AI System Programming Laboratory*

> **Not legal advice.** This register gathers, in one place, the agreements CCN works under, the licences of what CCN uses and publishes, the legal questions raised in our work, and what was found and decided. Everything here is for CCN's own use and for a solicitor to check; draft wording is not final until a solicitor has read it. Where a vendor's terms are quoted or summarised, the vendor's current published text governs.

## 1. How this register works

1. **Scope:** every legal matter in CCN's work: vendors' agreements, licences (ours and others'), intellectual property, personal data, and each application's own legal position.

2. **Relation to the rule book:** CCN's rules and laws (EU and Irish law, vendors' rules, project rules) are kept in `Production Notes/RulesAndLaws.md` in the private repository `lossofgenerality/packing-station`, summarised in GitHub ccn-hoshino-and-colleagues `common/rules-and-laws.md`. This register does not replace them; it records the agreements, licences and discussions behind them. Whether the two should be merged is an open question (section 9).

3. **Entries:** each agreement or licence has its own entry: what it is, what it allows, what it asks of CCN, where CCN relies on it, and the source. Each discussion is dated and kept in `discussions/`.

4. **Changes:** pushed to GitHub ccn-IP-legals only with the owner's permission (owner, 29 November 2026, 15:54).

## 2. CCN's own licence

5. **What CCN uses (decided by the owner, 9 December 2026, 19:30 to 19:40; discussion: `discussions/2026-12-09-cloning-and-distribution.md`).**

   5.1. **Models and content** (3D models, rigs, textures, poses and animations; renders, pictures, scenes, videos, sound, characters, papers, documents and data) carry "© Computational Classnotes · All rights reserved. No copying or cloning without written permission." No one may clone, copy, download for reuse, mirror, redistribute or adapt them without the written permission of Computational Classnotes: a signed letter or an email from the owner naming the person, the items, the use and the period.

   5.2. **Code** alone may be cloned, under the licence stated in its own repository or file (for example GPL-3.0-or-later for the Blender `bpy` layer of CCN Blender Lab). Cloning the code grants no right in any model or content that it loads, makes or shows.

   5.3. **CCN is not a distributor.** CCN distributes only models and content that it created itself. Work by anyone else is never distributed by CCN, even when it is public and its licence would allow redistribution (for example CC BY 4.0 or CC0); programmers and readers are referred to the original author's own site instead, with the author's name and the licence as the author states it.

   5.4. **Before 9 December 2026** every CCN work carried "© Computational Classnotes · CC BY-NC-SA 4.0" (Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International). A Creative Commons licence cannot be withdrawn from copies already received under it: such copies stay under CC BY-NC-SA 4.0. The new notice governs everything from 9 December 2026 and every copy taken after a work's notice changed.

   5.5. **Where the notices have changed:** GitHub ccn-hoshino-and-colleagues (its documents and brand files outside `apps/`, 9 December 2026) and this repository. The other repositories and the copies under `apps/` are to be changed at their source, each on its own. The rule in full: GitHub ccn-hoshino-and-colleagues, `common/rules-and-laws.md`, "Cloning and copying".

   5.6. A public GitHub repository can always be viewed and forked within GitHub under GitHub's Terms of Service. Models and content that must not be cloned belong in private repositories or outside GitHub.

   5.7. **CCN's own character and design 3D models** are kept in GitHub ccn-3d-models (private), the standard place for them (owner, 9 December 2026, 19:43). It holds only models that CCN created, and its `SOURCES.md` links to the original pages of third-party models without holding their files. Each kind of model has its own repository.

6. **A matter to decide: CC licences and software.** Creative Commons itself advises against applying its licences to software: *"CC urges creators not to apply CC licenses to software"*, recommending instead licences written for software (those of the Free Software Foundation, or those listed as open source by the Open Source Initiative). Most of CCN's repositories are software. Points for the owner and a solicitor:

   6.1. CC BY-NC-SA does not speak to things software licences cover, such as patents, source-code availability and the separation of code from documentation.

   6.2. If CCN wants to keep **non-commercial** terms for code, no OSI-approved open-source licence allows that, since open source forbids restricting fields of use; a source-available non-commercial software licence would be the nearest equivalent.

   6.3. If CCN prefers an **open-source** licence for code, the choice is between permissive (MIT, Apache 2.0) and copyleft (GPL, AGPL; CCN TV is already under the AGPL v3 through PeerTube, section 4.6).

   6.4. A common arrangement is two licences: one for software, and CC BY-NC-SA for documents, images, characters and other content.

   6.5. **Decided in part** (9 December 2026, item 5): content is no longer under CC BY-NC-SA, and code carries the licence of its own repository or file. Which software licence each repository should carry remains open (section 9, item 36).

7. **Third-party material inside CCN works** keeps its own licence. It must be listed (as in GitHub ccn-vtube `NOTICE.md`), with its notices kept.

## 3. Copyright in work made with AI assistance

8. **The question** (owner, 29 November 2026, 15:46): is the source code made in our work wholly the property of Computational Classnotes, and does Anthropic own or limit any of it? Discussion: `discussions/2026-11-29-ccn-vtube.md`, part 2.

9. **What Anthropic's terms say** (Consumer Terms, effective 8 October 2025, section 4):

   9.1. *"Subject to your compliance with our Terms, we assign to you all of our right, title, and interest—if any—in Outputs."* Inputs remain the user's.

   9.2. The Commercial Terms (business plans and the API) likewise state that the customer owns its Outputs and that Anthropic assigns to the customer its right, title and interest, if any, in them.

   9.3. **Conditions:** compliance with the Terms, which among other things forbid using the services to develop competing products or services, or to train AI models.

   9.4. **Training:** on consumer plans, Anthropic may use materials, Outputs included, to train its models unless the user opts out in the account settings.

10. **What the law says about authorship:**

    10.1. **United States:** the Copyright Office's report *Copyright and Artificial Intelligence, Part 2: Copyrightability* (29 January 2025) holds that copyright does not extend to purely AI-generated material, or material without sufficient human control over its expressive elements; but using AI to assist creation, or including AI-generated material in a larger human work, does not bar copyright in the human contribution.

    10.2. **European Union and Ireland:** a work is protected if it is original "in the sense that it is the author's own intellectual creation" (CJEU, *Infopaq*, 2009, and later judgments), which commentators read as requiring a human author's free and creative choices; how far AI-assisted output qualifies is unsettled, and is decided case by case. Irish law also contains a provision on computer-generated works (Copyright and Related Rights Act 2000), whose reach for AI is unsettled: a question for the solicitor.

11. **What follows for CCN:**

    11.1. Anthropic claims no ownership of what is made for CCN; what rights exist in it are assigned to the user (on CCN's account) under the Terms.

    11.2. The strength of CCN's copyright depends on human authorship: the owner's design briefs, choices, testing and decisions, and every edit by CCN's people, strengthen it; code generated with little human shaping may have thin or no protection (no one else would own it, but others might copy it).

    11.3. **Kept for that reason:** the records of creative direction (`data_agents_conversations` in GitHub ccn-hoshino-and-colleagues and in each project's records), the briefs, and the owner's decisions on each release.

    11.4. **Which account:** the Terms apply to the account holder. If Computational Classnotes is to hold the rights directly, the work should be done under an account held by or for the company (or assigned to it in writing); for the solicitor.

## 4. Vendors' agreements and licences

### 4.1. Anthropic (Claude)

12. **Agreement:** Consumer Terms of Service (or the Commercial Terms for business accounts and the API), with the Usage Policy. **CCN relies on it for:** all work done with Claude. **Asks of CCN:** compliance with the Terms and the Usage Policy; no competing products or model training from Outputs; checking Outputs before relying on them. **Ownership:** section 3. **Branding:** some CCN projects avoid naming the AI vendor on their pages (for example CDN Healthcare, owner, 27 November 2026).

### 4.2. GitHub (repositories and GitHub Pages)

13. **Agreement:** GitHub Terms of Service; GitHub Pages limits. **CCN relies on it for:** every repository, and the published sites (for example https://lossofgenerality.github.io/ccn-vtube/).

14. **GitHub Pages limits that matter:** Pages may not be used as free hosting for an online business, an e-commerce site, or a site *primarily directed at facilitating commercial transactions or providing commercial software as a service (SaaS)*, nor for sensitive transactions such as passwords or card numbers. Published sites may be no larger than 1 GB, with a soft bandwidth limit of 100 GB a month. CCN's sites are non-commercial today; **if any CCN application becomes paid or commercial, its hosting must move off GitHub Pages.**

### 4.3. Google (MediaPipe)

15. **Licence:** MediaPipe (the library, `@mediapipe/tasks-vision`) under the Apache License 2.0; the face-landmarker model is published by Google with an Apache 2.0 licence named in its model card. **CCN relies on it for:** face tracking in CCN VTube. **Asks of CCN:** keep the licence and notices (GitHub ccn-vtube `NOTICE.md`). **Data:** the model runs on the user's device; no image is sent to Google; the model file itself is fetched from Google's storage once.

### 4.4. Live2D (Cubism SDK): not used

16. **Licence:** the Cubism SDK is free to try and develop with; releasing content made with it needs Live2D's *SDK Release License (Publication License Agreement)*; individuals and small businesses (annual sales under ¥10 million) are exempt, **except for Expandable Applications**.

17. **Expandable Applications:** works with significant expandability, such as avatar systems into which users load their own models, need Live2D's review and a special Publication License Agreement **before release, for every publisher, whatever its size**. A VTubing app that loads users' Live2D models is one.

18. **Decision** (owner, 29 November 2026, 15:45): no Live2D for now; CCN improves its own 2D rig; Live2D later, either by applying for the Expandable Application licence, or for CCN's own characters only (no users' models), which would likely fall under the small-business exemption: to be confirmed with Live2D. Discussion: `discussions/2026-11-29-ccn-vtube.md`, part 1.

### 4.5. pixiv (VRoid Studio, VRoid Hub, Booth)

19. **VRoid Studio:** pixiv's guidelines allow models exported from VRoid Studio to be used for live streaming and for-profit appearances, sold, and edited in other software, as long as no special clause in a preset item's licence says otherwise. Models made by CCN in VRoid Studio are therefore usable by CCN, including on streams.

20. **Models made by others** (VRoid Hub, Booth): each model carries its own conditions of use, set by its author (for VRM, in the model itself: avatar use, violent, sexual and political uses, corporate and individual commercial use, redistribution). **For CCN:** check each model's conditions before using it on a stream; **publishing a model at a web address** (CCN VTube's `?vrm=`) is redistribution, allowed only when the model's conditions allow it.

21. **VRoid Hub API** (not used): signing in to VRoid Hub from inside an app needs a developer registration (client ID and secret) and OAuth 2.0; listed in CCN VTube's TODO, needing the owner's registration and a small server.

### 4.6. Open-source components in CCN applications

22. **three.js** (MIT), **@pixiv/three-vrm** (MIT), **MediaPipe** (Apache 2.0): CCN VTube; notices kept in `NOTICE.md` and `vendor/`.

23. **PeerTube** (Framasoft, GNU AGPL v3): CCN TV. Anyone who runs a modified PeerTube over a network must offer its source; CCN's own files in `ccn/` carry CCN's line.

24. **Other mirrors** (CCN Chain Lab): kept under their upstream licences (Apache 2.0, BSD-3-Clause), unchanged; a mirror is frozen at the last open version if upstream moves to a closed licence (GitHub ccn-hoshino-and-colleagues `projects/ccn-chain-lab.md`).

### 4.7. Wolfram (the CCN Cloud)

25. Covered by CCN's rule book (`packing-station`, Rules and laws) and GitHub ccn-hoshino-and-colleagues `common/cloud-accounts.md`; to be brought into this register when those agreements are gathered (section 9).

## 5. Applications and their legal position

### 5.1. CCN VTube (CCNV), GitHub ccn-vtube

26. **What it is:** a 2D and 3D avatar driven by the webcam and microphone, for streaming through OBS. https://lossofgenerality.github.io/ccn-vtube/

27. **Licences:** CCN's code and documents under CC BY-NC-SA 4.0 (but see section 2, item 6); third-party code under MIT and Apache 2.0 (`NOTICE.md`). The CCNV mark is CCN's own (GitHub ccn-hoshino-and-colleagues `common/brand/ccnv/`).

28. **Personal data:** the camera image, the voice and the user's models never leave the device; settings and models are kept in the browser's own storage on that device; the only download is Google's face model. No accounts, no analytics. **Diagnostics** (CCNV 1.0a8): **Record tracking data** saves numbers only (head angles, expression scores, eye openings), never images, to the user's own downloads; sent to CCN only if the user chooses. A face's tracking numbers could still be personal data in some readings: they should be treated as such when received, kept only as long as needed, and deleted after use.

29. **Avatars:** the built-in avatars are CCN's own; users' models are their own responsibility under their models' conditions (section 4.5); the app reminds users to check those conditions.

30. **Live2D:** not used (section 4.4). **VRoid Hub:** plain links only (section 4.5).

31. **Hosting:** GitHub Pages (section 4.2): fine while non-commercial.

### 5.2. Other CCN applications

32. To be added one by one, each with the same headings (what it is, licences, personal data, third-party content, hosting). Known so far from CCN's contexts: **CCN TV** (PeerTube, AGPL v3, section 4.6); **Pyon** and the free-form language (young people programming in the cloud: a regulatory document exists, GitHub ccn-pyon `docs/regulatory.md`); **CDN Healthcare** (no reference to the AI vendor, by the owner's rule); **CCN Chain Lab** (mirrors under their upstream licences).

## 6. Personal data (GDPR and the Irish Data Protection Act 2018)

33. Covered in full by CCN's rule book. For this register: CCN is a company, so the household exemption never applies; people in media and names in documents are personal data; new outside services get their own entry before use (GitHub ccn-hoshino-and-colleagues `common/rules-and-laws.md`).

## 7. Trademarks and names

34. Other companies' product names (VRoid, VRoid Hub, Booth, Live2D, OBS, MediaPipe, three.js) are used only to describe compatibility or links, never as CCN's own marks or in CCN's logos.

## 8. Discussions

35. **9 December 2026, CCN Blender Lab** (`discussions/2026-12-09-cloning-and-distribution.md`): no cloning of models or content without written permission, only the code (19:30); CCN is not a distributor (19:35); the notices change to "All rights reserved" (19:40).

    35.1. **29 November 2026, CCN VTube session** (`discussions/2026-11-29-ccn-vtube.md`): part 1, Live2D licensing (15:42–15:45); part 2, copyright in AI-assisted code (15:46); part 3, the VRoid hubs and model licences (02:33, 15:44); part 4, CC licences and software (found while opening this register, 16:00).

## 9. Open questions (for the owner and the solicitor)

36. **Licence for code:** content is decided (all rights reserved, section 2, item 5, 9 December 2026). Still open: which software licence each repository's code carries where it still says CC BY-NC-SA (non-commercial source-available, or open source).

37. **Which account holds the rights:** are the Anthropic, GitHub and other accounts held by Computational Classnotes, or by a person who must assign to the company (section 3, item 11.4)?

38. **Irish law on computer-generated works,** and its bearing on AI-assisted code (section 3, item 10.2).

39. **Live2D:** apply for the Expandable Application licence, or use Live2D for CCN's own characters only; confirm the exemption with Live2D (section 4.4).

40. **Tracking data sent by users** (CCN VTube diagnostics): how it is received, kept and deleted (section 5.1, item 28).

41. **Merging registers:** whether the rule book in `packing-station` and this register should become one, or link to each other as now (section 1, item 2).

42. **Commercial future:** if any CCN application becomes paid, its hosting (GitHub Pages) and its licences (non-commercial) must change first.

## 10. Sources

43. Anthropic, Consumer Terms of Service (effective 8 October 2025): https://www.anthropic.com/legal/consumer-terms

44. Anthropic, Commercial Terms of Service: https://www.anthropic.com/legal/commercial-terms

45. US Copyright Office, *Copyright and Artificial Intelligence, Part 2: Copyrightability* (29 January 2025): https://www.copyright.gov/newsnet/2025/1060.html

46. P. B. Hugenholtz and J. P. Quintais, "Copyright and Artificial Creation: Does EU Copyright Law Protect AI-Assisted Output?", IIC (2021): https://link.springer.com/article/10.1007/s40319-021-01115-0

47. Creative Commons, on CC licences and software: https://creativecommons.org/faq/ (and the CC0 FAQ, https://wiki.creativecommons.org/CC0_FAQ)

48. GitHub, GitHub Pages limits: https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits

49. Live2D, SDK Release License: https://www.live2d.com/en/sdk/license/ ; Expandable Applications: https://www.live2d.com/en/?p=607 ; Help, publication: https://help.live2d.com/en/?p=2558

50. pixiv, VRoid Studio Guidelines: https://vroid.com/en/studio/guidelines ; VRM conditions of use: https://developer.vroid.com/en/guidelines/conditions_of_use.html ; VRoid Hub API: https://developer.vroid.com/en/api

51. Google, MediaPipe Face Landmarker: https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker

## 11. Edicts

52. **[<mark>EDICT on the archiving of records and accounts</mark>](https://github.com/lossofgenerality/ccn-IP-legals/blob/main/edicts/2026-12-22-archiving.md)**, issued by Dara O Shayda, Founder, Officer and Director, 22 December 2026: `edicts/2026-12-22-archiving.md`.

---
© Computational Classnotes · All rights reserved. No copying or cloning without written permission.

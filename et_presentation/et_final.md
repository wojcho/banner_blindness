<!-- pandoc -t beamer --slide-level=2 et_final.md -o et_final.pdf -->

---
title:
- Banner Blindness
author:
- Wojciech Chodyń
theme:
- Singapore
date:
- 2026-12-15
aspectratio: 169
header-includes:
  - |
    \usepackage{fvextra}

    \DefineVerbatimEnvironment{Highlighting}{Verbatim}{
      commandchars=\\\{\},
      breaklines,
      breaknonspaceingroup,
      breakanywhere,
      formatcom=\footnotesize
    }

---

# Research problem

## Hypotheses and research questions

- Users are likely to skip over content which they judge to be similar to advertisement banners (long time to first fixation on AOI, short total duration of fixations within AOI, less fixations vs outside of AOI)
- Advertisements which have flashy styling, are relevant to the site content, and are positioned centrally are more likely to be focused over (shorter time to first fixation, longer total duration of fixations within AOI)
- Idleness and placement near navigational components increases visibility of the banners (longer total duration of fixations within AOI)

## Why use eyetracking?

- Eyetracking measures visual attention, where mouse tracking measures interaction
- Users are usually not likely to interact with ads, but their purpose is to make them aware of the advertised topic
- "Looked at but did not click" is a different outcome than "completely ignored", eyetracking allows more precision in measurement of uncommon actions

# Methodology

## The study

- Users were instructed to navigate specifically constructed websites and locate specific content on them (an image, an article, ...). Users were not informed that the study was focused on advertisements, to not influence their behavior.
- An engine for generation of a variety of websites was prepared using React, with configuration options including custom website text and images, according to provided JSON. Ad content and placement was also made configurable.
- A few sample website configurations were prepared using the engine.
- Preparation of new websites guaranteed that they were new to the users, avoiding the cofounding effect of familiarity on navigation.
- For each user (N=5), the same timeline was used, because the sample size was small, to be able to compare whether there is a significant difference in behavior between the users.

## Influence of pilot trials

- Users were not asked about content of the banners after each task, because that revealed the real purpose of the study, and influenced their behavior
- The tradeoff is lack of information whether the users have memorized the content of the advertisements
- Main focus of the experiments is attention

## Tobii Timeline, TOI, AOI

- Timeline began with calibration, and afterwards, for each task, there were: task instruction (text impulse), website on which to complete the task (web impulse, settings were routed using the URL).
- Areas of Interest - areas of ad banners
- Times of Interest - duration of the web stimuli

\centering

![Tobii Pro Lab Timeline](./timeline.png){width=75%}

\raggedright

# Quantitative results

## Captcha

- Basic test with static banner

\centering

![Captcha website](./captcha1.png){width=75%}

\raggedright

## Encyclopedia

- Banner on side (biology) vs
- Banner on top (history)

\centering

![Encyclopedia biology](./encyclopedia-nature.png){width=50%}\hfill
![Encyclopedia history](./encyclopedia-history.png){width=50%}

\raggedright

## E-commerce

- Flashy banner with a face on side (technology) vs
- Generic banner on top (clothes)

\centering

![E-commerce technology](./ecommerce-technology.png){width=50%}\hfill
![E-commerce clothing](./ecommerce-clothing.png){width=50%}

\raggedright

## Newspaper

- Generic on top (politics) vs
- Flashy on side (finance)

\centering

![Newspaper politics](./newspaper-politics.png){width=50%}\hfill
![Newspaper finance](./newspaper-finance.png){width=50%}

\raggedright

## Gallery

- Generic (landmarks) vs
- Flashy (nature)

\centering

![Gallery landmarks](./gallery-landmarks.png){width=50%}\hfill
![Gallery nature](./gallery-nature.png){width=50%}

\raggedright

## Summary

\centering

![Time to first fixation](./time_to_first_fixation_AOI.png){width=90%}

\raggedright

## Summary

\centering

![Metrics per recording](./metrics_per_recording.png){width=90%}

## Summary

\centering

![Paired metrics](./paired_metrics_by_stimulus.png){width=90%}

\raggedright

\raggedright

## Summary

- Time to first fixation on advertisement content is varied. In some cases (newspaper politics), although the first fixation on the banner occurs quickly, gaze of the user quickly shifts elsewhere, and total percentage of fixations on the banner is small. Placement which required extra navigation resulted in long time to first fixation in AOI.
- Flashy banner style, faces, or related text did not seem to influence user attention.
- Attention correlated most with placement near navigational elements (ecommerce), and lack of alternatives (captcha), staticness of overlay (gallery). That most likely was accidental attention, because the users did not start reading the banners.
- During later tasks, users fixated on the banners less. Effect of banner blindness might be increased by familiarity with the website interface and task.

# Qualitative results

## Differences in usage by users - heatmaps

\centering

![User who did not rely on menus](./totalh2.png){width=50%}\hfill
![User who relied on menus](./totalh4.png){width=50%}

\raggedright

## Differences in usage by users - spider plot

\centering

![User who did not rely on menus](./total2.png){width=50%}\hfill
![User who relied on menus](./total4.png){width=50%}

\raggedright

## Opacity plot - newspaper

Banners on the side and on the top are smilarly skipped

\centering

![Opacity plot, top banner](./newspapero.png){width=50%}\hfill
![Opacity plot, side banner](./newspapero2.png){width=50%}

\raggedright

## Opacity plot - encyclopedia

Staticness with user view improves attention share

\centering

![Opacity plot, top banner](./encyclopediao.png){width=50%}\hfill
![Opacity plot, side banner](./encyclopediao2.png){width=50%}

\raggedright

## Heatmap - E-commerce

Placement near interface elements has more effect than flashy style and faces

\centering

![Heatmap, generic top banner](./ecommerce.png){width=50%}\hfill
![Heatmap, flashy side banner](./ecommerce2.png){width=50%}

\raggedright

## Spider plot

Advertisement banner is a "hot potato". User observes it on their way to search, but quickly moves elsewhere.

\centering

![Encyclopedia, flashy top banner](./encyclopedias.png){width=90%}

\raggedright

# Conclusions

## Conclusions

- Time to first fixation on advertisement content is varied. In some cases (newspaper politics), although the first fixation on the banner occurs quickly, gaze of the user quickly shifts elsewhere, and total percentage of fixations on the banner is small. Placement which required extra navigation resulted in long time to first fixation in AOI.
- Flashy banner style, faces, or related text did not seem to influence user attention.
- Attention correlated most with placement near navigational elements (ecommerce), and lack of alternatives (captcha), staticness of overlay (gallery). That most likely was accidental attention, because the users did not start reading the banners. Spider plots confirm that, gaze paths leading to fixations over banners indicate accidental seizure of attention, which is later quickly corrected by the user.
- During later tasks, users fixated on the banners less. Effect of banner blindness might be increased by familiarity with the website interface and task.
- Users are focused on their tasks, and exhibit banner blindness, skipping over advertisement banners.

# Limitations

## Limitations

- Sample size was N=5. The study has mostly explorational character.
- The tested persons who were about to be tested had opportunity to observe the test setup. This has made user interaction more targeted among test subjects tested later. 
- Content of the pages influenced the results, as some of the user tasks were harder than others, resulting in cofounding.
- Only one timeline was tested, without randomization of order of impulses.

## Thank you for your attention

- The results of the experiments have been presented
- I can attempt to answer questions, if anyone would have them

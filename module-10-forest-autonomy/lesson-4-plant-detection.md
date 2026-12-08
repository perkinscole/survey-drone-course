# Module 10, Lesson 4: Finding the plants by machine

**Goal:** build a classifier that marks reed in tiles cut from your own survey photos, and report its precision and recall honestly: tested on ground it never saw, and checked against your Module 6 ground check.

**Serves:** MR-1 (detect Phragmites stands 2 m across or larger), MR-12 (a patch table and a ground check).

**You need:**

- Laptop with Python 3, numpy, pytest and Pillow (`pip install pillow`)
- Your survey photos from Module 6, or the rehearsal photos over the tarp. If you have neither yet, use the module's synthetic set and say so in your record
- Your Module 6 `annotations.csv` and your ground check notes and photos
- `code/detect/` and `code/learner_exercises.py`

Laptop only. No battery is connected and nothing flies, so there is no safety check block.

## 1. On the job (3 min)

A mapping team reports that its reed classifier is 98% accurate. A reviewer asks one question: were the test tiles cut from the same stands as the training tiles? They were. Scored again on a marsh the classifier had never seen, it finds two stands in three, and one call in four is flattened grass. The first number was true and useless. The second one is what the weed crew will live with.

## 2. Concept (12 min)

In Module 4 you found the tarp with fixed limits on color and size. Real reed needs more than that, because flattened marsh grass is the same tan. A **classifier** learns its own rule from examples you label.

![The same tiles, split two ways](diagrams/l4-concept-split.svg)

**Tiles.** Cut each photo into squares and label each one reed or not reed. At 60 m a 128 pixel tile is about 2.3 m across, close to the 2 m stand of MR-1.

**Features.** Each tile becomes a few numbers. **Color** features: the share of red, green and blue, and indices built from them, such as excess green (2g - r - b), which is high for live green plants and low for dead tan ones. **Texture** features: how much brightness varies inside the tile, and in which direction. Standing stems make streaks.

**The classifier.** A **decision tree** asks a chain of yes or no questions about the features. A **random forest** trains many trees on random resamples and lets them vote. A 2023 study of Phragmites in Minnesota wetlands compared random forest with two other methods on color drone images. The Great Lakes study cited in MISSION.md grouped pixels into objects first and classified those.

**The split.** You hold back some tiles to test on. Tiles from one stand look alike. Shuffle all tiles and the test set is full of near copies of training tiles: the classifier is being asked what it has already seen. **Split by location**: hold back whole photos or whole stands.

**Two scores:**

- **Precision**: of the tiles the classifier called reed, the share that are reed. Low precision sends the crew to grass.
- **Recall**: of the tiles that are reed, the share it found. Low recall leaves stands on the marsh.

**Truth.** A label you typed while looking at the photo is an observer's opinion. The only tiles whose truth you know are the ones you stood in front of on the ground check.

**What goes wrong:**

- **Season.** Trained on tan winter stems, it knows nothing about green summer reed.
- **Light.** Brightness and color shift with sun angle and cloud. A rule that leans on brightness fails on the next flight.
- **Look-alikes.** Other tall tan plants. Cattail is a likely one on a freshwater marsh. Your ground check says which ones your site has.

**Picture it.** Think of learning to sort ripe apples from unripe ones using crates from three orchards. Apples from one crate share a variety, a soil and the same marks, as tiles from one stand share light, season and background. Practice on half of each crate and test on the other halves (the random split) and you score well partly because you know those crates, while a crate from an orchard you have never seen (the split by location) gives the score a new site will give you. Of the apples you put in the ripe bin, the share that are ripe is precision, and of all the ripe apples, the share that reached the bin is recall. Where the picture breaks: you can bite any apple to learn the truth, while for tiles the truth is known only where you stood on the ground check, and every other label is your opinion from the photo.

## 3. Bench demo (20 min)

### Stage 1: features on synthetic tiles (8 min)

![From a tile to numbers to votes](diagrams/l4-bench-features.svg)

The synthetic set is **made up by a script**: 768 small tiles from 8 imaginary sites, each site with its own light. Reed is tan and streaky, flattened grass is tan and smoother, water is dark, brush is rough.

1. Open `detect/features.py`. Nine numbers per tile. Pick the two you think separate reed from flattened grass best. Write them down.
2. In a Python prompt:

```
from detect.make_synthetic import make_tiles, KINDS
from detect.features import features, FEATURE_NAMES
tiles, y, blocks, patches, kinds = make_tiles()
X = features(tiles)
for k, name in enumerate(KINDS):
    print(name, dict(zip(FEATURE_NAMES, X[kinds == k].mean(axis=0).round(3))))
```

3. Compare reed with flat_grass, feature by feature. Which numbers differ, and which are nearly the same?

### Stage 2: two splits, two answers (12 min)

1. **Predict:** precision and recall with a random split, and with a split by site. Write four numbers.
2. Run:

```
cd module-10-forest-autonomy/code
python3 -m detect.evaluate
```

3. Read the per site table under the location split. Some sites score far below others. Those are the sites whose light or whose reed is least like the rest.
4. Run it again with `--no-brightness`. See which way each score moves.
5. Optional: `pip install scikit-learn`, then `python3 -m detect.compare_sklearn`. A well known library's random forest shows the same gap. The gap is in the data, not in the teaching code.

## 4. Build task (35 min)

![Photos to tiles to labels to scores to a marked photo](diagrams/l4-build-pipeline.svg)

If you have no survey photos yet, do steps 1 to 5 on the demo photos and repeat them after your survey. `python3 -m detect.make_demo_photos demo` writes four small synthetic photos to `demo/photos` and the answers to `demo/truth.csv`. Their tiles are 24 pixels, so use `--tile 24 --every 1` in steps 1 and 5. Label by eye first, then check yourself against the answers.

### Step 1: cut tiles (5 min)

Copy 8 to 12 survey photos that between them show **at least four different reed stands** and plenty of other ground into a folder. Then:

```
python3 -m detect.tile_photos my_photos work --tile 128 --every 4
```

`--every 4` keeps one tile in four, so you are not asked to label thousands.

### Step 2: label (12 min)

Open `work/labels.csv` in a spreadsheet and the `work/tiles/` folder in an image viewer, side by side.

1. Type **1** for a tile that is mostly reed, **0** for a tile with no reed. Leave mixed and unsure tiles **empty**. Aim for 150 labeled tiles or more, with at least 40 reed.
2. The `block` column is the photo name. **If two photos show the same stand, give them the same block name.** The 75% overlap of MR-5 means neighboring photos do. One block per stand, or per flight line, is the safe choice.
3. For every tile that covers a patch you visited on the Module 6 ground check, change `source` from `map` to `ground`, and make sure its label is what you saw standing there, including the patches that turned out **not** to be reed.

### Step 3: write your own feature (6 min)

Finish `reed_feature` in `learner_exercises.py`: one number that is higher for standing reed than for the rest, built from what you saw in the bench demo and in your own tiles. Then:

```
LEARNER=1 python3 -m pytest tests/test_learner_exercises.py -k reed -v
```

The test also darkens the tiles and checks your number still works.

### Step 4: score it (7 min)

**Predict** (part 5), then:

```
python3 -m detect.evaluate --labels work/labels.csv
python3 -m detect.evaluate --labels work/labels.csv --no-brightness
```

Write down, for the location split: precision, recall, and the three counts behind them (hits, false alarms, misses). Then the ground check line, with its counts.

### Step 5: mark a photo and look (5 min)

```
python3 -m detect.predict work/labels.csv my_photos/ONE_PHOTO.jpg marked.png --tile 128
```

Use a photo that is **not** in your labeled set. Open `marked.png`. Each box is a tile called reed. Find one false alarm and one miss by eye, and say what the tile looks like.

Save `labels.csv`, both score outputs and `marked.png` in `build-record/mission/m10-detector/`.

### Definition of done

- `labels.csv` has **150 or more labeled tiles from 4 or more blocks**, or you used the demo photos and wrote that down.
- You report **precision and recall from the location split, with hits, false alarms and misses**, next to the random split numbers.
- You report the ground check line, or state that no labeled tile was ground checked.
- `reed_feature` passes its test.
- `marked.png` exists, with one false alarm and one miss described in a sentence each.

## 5. Predict and explain (10 min)

Before step 4, write down:

1. Location split precision and recall on your own tiles, as two numbers.
2. How far below the random split each will be.
3. Which kind of ground will produce the most false alarms at your site.
4. Whether leaving out brightness will raise or lower recall on the held-out photos, and why.

Measure, compare, then explain aloud to the river group what your detector's two numbers mean for a crew deciding where to send a boat. Use the tutor prompt in [tutor/lesson-4.md](tutor/lesson-4.md).

## 6. Industry note (5 min)

Remote sensing teams report a classifier with a **confusion matrix** from held-out reference data: rows of what the map says, columns of what is on the ground. For each class it gives user's accuracy (the same idea as precision) and producer's accuracy (the same idea as recall). The reference data come from field visits or from separate, better imagery, never from the tiles used to train. Published Phragmites studies report both numbers for each class, and the Great Lakes study found dead Phragmites the weaker class.

One way it could be better: many reports give one accuracy number from a random split of points that sit close together on the ground, which flatters the result. Researchers have argued for years about how to fix this, and they do not agree on one method. What is not in dispute is that you should say how the test data were chosen. Write one sentence in your record: "Tested on N photos held out as whole blocks, M tiles, K of them ground checked."

## 7. Log entry (5 min)

- One line in [BUILD_LOG.md](../BUILD_LOG.md): location split precision and recall with counts, and the commonest false alarm. One photo or screenshot: `marked.png` with the false alarm and the miss circled.
- Fill in today's row in [PROGRESS.md](../PROGRESS.md).

### Sources

- [Brooks and others, 2021, Remote Sensing 13:1895, low cost drones and object-based mapping of live and dead Phragmites](https://pubs.usgs.gov/publication/70221566) (cited in MISSION.md. Read as a search summary only: object-based image analysis, four classes, dead Phragmites the weaker class)
- [Anderson and others, 2023, Remote Sensing 15:989, machine learning and object-based analysis of Phragmites on color drone imagery](https://www.mdpi.com/2072-4292/15/4/989) (random forest compared with a neural network and a support vector machine. Read as a search summary only)
- [Evans, Cramer, Scholl and Lentz, 2024, Remote Sensing 16:4691, color against multispectral cameras for Phragmites](https://www.usgs.gov/publications/pragmatically-mapping-phragmites-unoccupied-aerial-systems-a-comparison-invasive) (cited in MISSION.md. Read as a search summary only: reports overall accuracy and Phragmites recall, and that results varied by site)
- [de Bruin and others, on validating maps made by machine learning](https://edepot.wur.nl/569552) (found by search. The summary says it sets out both sides of the argument over testing on spatially separate data: Roberts and others 2017 and Ploton and others 2020 for it, Wadoux and others 2021 against. Read as a search summary only)
- [scikit-learn on PyPI](https://pypi.org/project/scikit-learn/) (optional install, checked 2026-12-07)
- [NEIWPCC, 2026, Phragmites mapping test flight in the Hudson River estuary](https://neiwpcc.org/2026/11/02/new-phragmites-mapping-approach-gets-a-test-flight-in-the-hudson-river-estuary/) (cited in MISSION.md: stems stand through winter, short young stands may be missed)

None of the papers could be opened from the course build environment. Each line above says what was read. Before you cite any of them in a report, open it yourself. See [TO-VERIFY.md](TO-VERIFY.md).

# Master map route-walk verification

Map: Oak Street vertical (x 44-56), Pine Street horizontal (y 44-56).
School top left, library top right, café bottom left, park bottom right.
Sidewalk lanes inside block edges; crosswalks across Oak at y 58.5/41.5/8.5,
across Pine at x 41.5/58.5. Every route below was walked segment by segment
on this geometry by town_map.walk_route (assertions on lanes and crosswalks).

## story_school_library: [(25, 58.5), (75, 58.5)]
- headings east; turns none (straight)
- crosses Oak Street at the y=58.5 crosswalk

## story_library_park: [(75, 58.5), (58.5, 58.5), (58.5, 25)]
- headings west -> south; turns ['left']
- crosses Pine Street at the x=58.5 crosswalk

## story_park_cafe: [(58.5, 25), (58.5, 8.5), (25, 8.5)]
- headings south -> west; turns ['right']
- crosses Oak Street at the y=8.5 crosswalk

## practice_cafe_library_suggested: [(25, 41.5), (41.5, 41.5), (41.5, 58.5), (75, 58.5)]
- headings east -> north -> east; turns ['left', 'right']
- crosses Pine Street at the x=41.5 crosswalk
- crosses Oak Street at the y=58.5 crosswalk

## practice_school_park: [(25, 58.5), (41.5, 58.5), (41.5, 41.5), (75, 41.5)]
- headings east -> south -> east; turns ['right', 'left']
- crosses Pine Street at the x=41.5 crosswalk
- crosses Oak Street at the y=41.5 crosswalk

## Practice Page 2 clues (street named, one clear answer each)
- Across Oak Street from the school: library (east across Oak).
- Across Pine Street from the school: café (south across Pine).
- Across Pine Street from the library: park (south across Pine).
- Without the street name, café and park could each be 'across a street'
  from school/library, so every clue names its street.

## Practice Page 4 frame agreement
Route headings east -> south -> east = straight, right, left.
Frame: 'First go ___. Then turn ___. Then turn ___.' Answers: straight, right, left.
Left turn modeled in story Page 8, right turn modeled in story Page 10,
before independent identification on Practice Page 4.


program = 'vgovogorroggbbgoobovbrgbvggrbvoggbvorbvbvovvovorogbrvrvrogggogoggvggrgrrbgogbborbbgbbrbrorgvgrvgbggrrbrrvvggovogvgrborbobrbogovroogvggrgrorbrovrogroggbvgggbgoorrrbrvogvbvvoooogrvvvbbvggoroggrvbogrrvorvbrbovbgvborogrgrbgbggrrrrvvrrbgorgborbvgrvrrogrggrrggrbbbbvovrorrrrvbvorgrvogbvgoorbvggggrogobvbgvgvoogrgvoggbbvogogbrgggvbvovvvbvrogorvbrbrrrrvovggrrvogoggrovvgggggbrbbbvbvgbogobbvrgvobvbgvbbvvgorvgrgogoobgvrvbvggorrrogrrbgbvgooggggoogogbgrrvoorrvgvbrgorgggbgvgovrrvrbgvgrrrvgogrvrgobggvbrgbgrvoggggovogorovvvorrgrorvorbvvrrgbbrgbrggbvggbbrorggboggvrobvbrgoorgvgrrbrovgrgbrgrobbgvvgbbooogovogvgovrbrogvrrvoborggvrvrvvrrgvvggvgbvogggrvgoogvrgrvrroggbrgvgbgorbgorrgbbvgbbbgovrvvgorrbvgvbvovvoovvgvgggbooovrvrrrgogbbogbgogrbrbbgrvbbrbvbgvrbgobgrobgggggorgggrrgoggrgrgvrrbgbobggbvrbrbggrogrborvvvbrbbrogrrggrovgrgvovgvorrrogobgogrvogvrgrgvovrgvgrrrrgobgvrvrbbgrgoorgrgbggrrobbgborbogbbvrvobgbbggbggogorrgoovoggobgggvvovbrogggvbgogobobgvbgbgogrvvbrgvrgrgbovbogrobogbogoogorbrgbrrbrrgroogggrbbggrbbggvborgroogrvrgvovvvooobbggrogvobogvgobooogoooggrogooggvvborogrgbbooorgvgovb'

def distance(curr, next):
  res = 0
  colors = 'roygbvroygbv'
  idx = colors.index(curr)

  while True:
    res += 1
    idx += 1
    if colors[idx] == next:
      return res

result = 0
curr = 'r'

for next in program:
  result += distance(curr, next)
  curr = next

# print(result)

color_freq ={
  'r': 0,
  'o': 0,
  'y': 0,
  'g': 0,
  'b': 0,
  'v': 0,
}

for char in program:
  color_freq[char] += 1

maximized_program = 'r' * color_freq['r'] + 'v' * color_freq['v'] + 'b' * color_freq['b'] + 'g' * color_freq['g'] + 'y' * color_freq['y'] + 'o' * color_freq['o']

result = 0
curr = 'r'
for next in maximized_program:
  result += distance(curr, next)
  curr = next

print(result)


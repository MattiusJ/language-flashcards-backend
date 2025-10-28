# Add index to json language files. Useful when needing to handle large amounts of data.
import json

fil_loc = '../data/'
fil_name = '' # update: e.g colours.json

new_list = []
index = 1

def get_item_str(index):
    return "{'index': %s, " % index

with open(fil_loc + fil_name, 'r', encoding='utf-8') as json_file:
    data = json.load(json_file)
    
# {'word': 'pequeno', 'english': 'small', 'finnish': 'pieni'}
for item in data:
    item.update({'index': index})
    new_list.append(item)
    print(new_list[index-1])
    index = index + 1

try:
    with open(fil_loc + '_'+ fil_name, 'w', encoding='utf-8') as file:
        json.dump(new_list, file, ensure_ascii=False)
except IOError as e:
    print(f"Error writing to file: {e}")
except json.JSONDecodeError as e:
    print(f"Error encoding JSON: {e}")
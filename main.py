from fastapi import FastAPI
import uvicorn
import joblib
from pydantic import BaseModel

model = joblib.load('random_mushroom.pkl')
scaler = joblib.load('scaler_mushroom.pkl')


mushroom_app = FastAPI()

class MushroomSchema(BaseModel):
    cap_shape: object
    cap_surface: object
    cap_color: object
    bruises: object
    odor: object
    gill_attachment: object
    gill_spacing: object
    gill_size: object
    gill_color: object
    stalk_shape: object
    stalk_root: object
    stalk_surface_above_ring: object
    stalk_surface_below_ring: object
    stalk_color_above_ring: object
    stalk_color_below_ring: object
    veil_type: object
    veil_color: object
    ring_number: object
    ring_type: object
    spore_print_color: object
    population: object
    habitat: object


cap_shape_list = ['b', 'c', 'f', 'k', 's', 'x']
cap_surface_list = ['f', 'g', 's', 'y']
cap_color_list = ['b', 'c', 'e', 'g', 'n', 'p', 'r', 'u', 'w', 'y']
bruises_list = ['f', 't']
odor_list = ['a', 'c', 'f', 'l', 'm', 'n', 'p', 's', 'y']
gill_attachment_list = ['a', 'f']
gill_spacing_list = ['c', 'w']
gill_size_list = ['b', 'n']
gill_color_list = ['b', 'e', 'g', 'h', 'k', 'n', 'o', 'p', 'r', 'u', 'w', 'y']
stalk_shape_list = ['e', 't']
stalk_root_list = ['?', 'b', 'c', 'e', 'r']
stalk_surface_above_ring_list = ['f', 'k', 's', 'y']
stalk_surface_below_ring_list = ['f', 'k', 's', 'y']
stalk_color_above_ring_list = ['b', 'c', 'e', 'g', 'n', 'o', 'p', 'w', 'y']
stalk_color_below_ring_list = ['b', 'c', 'e', 'g', 'n', 'o', 'p', 'w', 'y']
veil_type_list = ['p']
veil_color_list = ['n', 'o', 'w', 'y']
ring_number_list = ['n', 'o', 't']
ring_type_list = ['e', 'f', 'l', 'n', 'p']
spore_print_color_list = ['b', 'h', 'k', 'n', 'o', 'r', 'u', 'w', 'y']
population_list = ['a', 'c', 'n', 's', 'v', 'y']
habitat_list = ['d', 'g', 'l', 'm', 'p', 'u', 'w']


@mushroom_app.post('/predict', response_model=dict)
async def predict_mushroom(mushroom: MushroomSchema):
    mushroom_data = mushroom.dict()



    cap_shape = mushroom_data.pop('cap_shape')
    cap_shape_1_0 = [
        # b, c, x, f, k, s
        1 if cap_shape == i else 0 for i in cap_shape_list
    ]

    cap_surface = mushroom_data.pop('cap_surface')
    cap_surface_1_0 = [
       # f, g, y, s
        1 if cap_surface == i else 0 for i in cap_surface_list
    ]

    cap_color = mushroom_data.pop('cap_color')
    cap_color_1_0 = [
        # n, b, c, g, r, p, u, e, w, y
        1 if cap_color == i else 0 for i in cap_color_list
    ]


    bruises = mushroom_data.pop('bruises')
    bruises_1_0 = [
        1 if bruises == i else 0 for i in bruises_list
    ]

    odor = mushroom_data.pop('odor')
    odor_1_0 = [
        # a, l, c, y, f, m, n, p, s
        1 if odor == i else 0 for i in odor_list
    ]


    gill_attachment = mushroom_data.pop('gill_attachment')
    gill_attachment_1_0 = [
        # a, d, f, n
        1 if gill_attachment == i else 0 for i in gill_attachment_list
    ]

    gill_spacing = mushroom_data.pop('gill_spacing')
    gill_spacing_1_0 = [
        # c, w, d
        1 if gill_spacing == i else 0 for i in gill_spacing_list
    ]

    gill_size = mushroom_data.pop('gill_size')
    gill_size_1_0 = [
        # b, n
        1 if gill_size == i else 0 for i in gill_size_list
    ]


    gill_color = mushroom_data.pop('gill_color')
    gill_color_1_0 = [
        # k, n, b, h, g, r, o, p, u, e, w, y
        1 if gill_color == i else 0 for i in gill_color_list
    ]


    stalk_shape = mushroom_data.pop('stalk_shape')
    stalk_shape_1_0 = [
        # e, t
        1 if stalk_shape == i else 0 for i in stalk_shape_list
    ]


    stalk_root = mushroom_data.pop('stalk_root')
    stalk_root_1_0 = [
        # b, c, u, e, z, r,
        1 if stalk_root == i else 0 for i in stalk_root_list
    ]


    stalk_surface_above_ring = mushroom_data.pop('stalk_surface_above_ring')
    stalk_surface_above_ring_1_0 = [
        # f, y, k, s
        1 if stalk_surface_above_ring == i else 0 for i in stalk_surface_above_ring_list
    ]


    stalk_surface_below_ring = mushroom_data.pop('stalk_surface_below_ring')
    stalk_surface_below_ring_1_0 = [
        # f, y, k, s
        1 if stalk_surface_below_ring == i else 0 for i in stalk_surface_below_ring_list
    ]

    stalk_color_above_ring = mushroom_data.pop('stalk_color_above_ring')
    stalk_color_above_ring_1_0 = [
        # n, b, c, g, o, p, e, w, y
        1 if stalk_color_above_ring == i else 0 for i in stalk_color_above_ring_list
    ]


    stalk_color_below_ring = mushroom_data.pop('stalk_color_below_ring')
    stalk_color_below_ring_1_0 = [
        # a, l, c, y, f, m, n, p, s
        1 if stalk_color_below_ring == i else 0 for i in stalk_color_below_ring_list
    ]


    veil_type = mushroom_data.pop('veil_type')
    veil_type_1_0 = [
        # p, u
        1 if veil_type == i else 0 for i in veil_type_list
    ]


    veil_color = mushroom_data.pop('veil_color')
    veil_color_1_0 = [
        # n, o, w, y
        1 if veil_color == i else 0 for i in veil_color_list
    ]


    ring_number = mushroom_data.pop('ring_number')
    ring_number_1_0 = [
        # n, o, t
        1 if ring_number == i else 0 for i in ring_number_list
    ]


    ring_type = mushroom_data.pop('ring_type')
    ring_type_1_0 = [
        # c, e, f, l, n, p, s, z
        1 if ring_type == i else 0 for i in ring_type_list
    ]


    spore_print_color = mushroom_data.pop('spore_print_color')
    spore_print_color_1_0 = [
        # k, n, b, h, r, o, u, w, y
        1 if spore_print_color == i else 0 for i in spore_print_color_list
    ]


    population = mushroom_data.pop('population')
    population_1_0 = [
        # a, c, n, s, v, y
        1 if population == i else 0 for i in population_list
    ]


    habitat = mushroom_data.pop('habitat')
    habitat_1_0 = [
        # g, l, m, p, u, w, d
        1 if habitat == i else 0 for i in habitat_list
    ]



    data = list(mushroom_data.values()) + cap_shape_1_0 + cap_surface_1_0 + cap_color_1_0 + bruises_1_0 + odor_1_0 + gill_attachment_1_0 + gill_spacing_1_0 + gill_size_1_0 + gill_color_1_0 + stalk_shape_1_0 + stalk_root_1_0 + stalk_surface_above_ring_1_0 + stalk_surface_below_ring_1_0 + stalk_color_above_ring_1_0 + stalk_color_below_ring_1_0 + veil_type_1_0 + veil_color_1_0 + ring_number_1_0 + ring_type_1_0 + spore_print_color_1_0 + population_1_0 +habitat_1_0

    scaled_data = scaler.transform([data])
    pred = model.predict(scaled_data)[0]
    new_data = {1: 'poisonous' , 0: 'edible'}
    return {'Mushroom': new_data[pred]}


if __name__ == '__main__':
    uvicorn.run(mushroom_app, host='127.0.0.1', port=9000)


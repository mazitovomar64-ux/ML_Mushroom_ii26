import streamlit as st
import requests

api_url = 'http://127.0.0.1:9000/predict'

st.title('Mushroom')

cap_mush = st.selectbox('cap_shape', ['b', 'c', 'f', 'k', 's', 'x'])
caps_mush = st.selectbox('cap_surface', ['f', 'g', 's', 'y'])
car_mush = st.selectbox('cap_color', ['b', 'c', 'e', 'g', 'n', 'p', 'r', 'u', 'w', 'y'])
bruises_mush = st.selectbox('bruises', ['f', 't'])
odor_mush = st.selectbox('odor', ['a', 'c', 'f', 'l', 'm', 'n', 'p', 's', 'y'])
gil_mush = st.selectbox('gill_attachment', ['a', 'f'])
gill_mush = st.selectbox('gill_spacing', ['c', 'w'])
gills_mush = st.selectbox('gill_size', ['b', 'n'])
gilla_mush = st.selectbox('gill_color', ['b', 'e', 'g', 'h', 'k', 'n', 'o', 'p', 'r', 'u', 'w', 'y'])
stalk_mush = st.selectbox('stalk_shape', ['e', 't'])
stalk_root_mush = st.selectbox('stalk_root', ['?', 'b', 'c', 'e', 'r'])
stalk_above_mush = st.selectbox('stalk_surface_above_ring', ['f', 'k', 's', 'y'])
stalk_below_mush = st.selectbox('stalk_surface_below_ring', ['f', 'k', 's', 'y'])
stalk_col_mush = st.selectbox('stalk_color_above_ring', ['b', 'c', 'e', 'g', 'n', 'o', 'p', 'w', 'y'])
stalk_color_mush = st.selectbox('stalk_color_below_ring', ['b', 'c', 'e', 'g', 'n', 'o', 'p', 'w', 'y'])
veil_mush = st.selectbox('veil_type', ['p'])
veil_c_mush = st.selectbox('veil_color', ['n', 'o', 'w', 'y'])
ring_mush = st.selectbox('ring_number', ['n', 'o', 't'])
ring_type_mush = st.selectbox('ring_type', ['e', 'f', 'l', 'n', 'p'])
spore_mush = st.selectbox('spore_print_color', ['b', 'h', 'k', 'n', 'o', 'r', 'u', 'w', 'y'])
population_mush = st.selectbox('population', ['a', 'c', 'n', 's', 'v', 'y'])
habitat_mush = st.selectbox('habitat', ['d', 'g', 'l', 'm', 'p', 'u', 'w'])


mushroom_data = {
'cap_shape': cap_mush,
'cap_surface':caps_mush,
'cap_color': car_mush,
'bruises': bruises_mush,
'odor': odor_mush,
'gill_attachment': gil_mush,
'gill_spacing': gill_mush,
'gill_size': gills_mush,
'gill_color': gilla_mush,
'stalk_shape': stalk_mush,
'stalk_root': stalk_root_mush,
'stalk_surface_above_ring': stalk_above_mush,
'stalk_surface_below_ring': stalk_below_mush,
'stalk_color_above_ring': stalk_col_mush,
'stalk_color_below_ring': stalk_color_mush,
'veil_type': veil_mush,
'veil_color': veil_c_mush,
'ring_number': ring_mush,
'ring_type': ring_type_mush,
'spore_print_color': spore_mush,
'population': population_mush,
'habitat': habitat_mush
}


if st.button('Предсказать'):
    try:
        answer = requests.post(api_url, json=mushroom_data, timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            st.success(f'Result: {result.get('Mushroom')}')
        else:
            st.error(f'Ошибка: {answer.status_code}')
    except requests.exceptions.RequestException:
        st.error(f'Не удалось соединиться с API')
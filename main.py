# -*- coding: utf-8 -*-
import pandas as pd
import plotly.express as px
import streamlit as st


st.set_page_config(page_title = 'DashVacina', layout='wide')

df = pd.read_csv('vacinacao_corrigido.csv')

st.title("DASHVACINA: Um Dashboard sobre os Dados de Vacinação")



df['date'] = pd.to_datetime(df['date'])

colunas_numericas = ['total_vaccinations', 'people_fully_vaccinated', 'daily_vaccinations']
df[colunas_numericas] = df[colunas_numericas].apply(pd.to_numeric, errors='coerce')


df['location'] = df['location'].str.strip()
df['location'] = df['location'].str.upper()
df['location'] = df['location'].str.replace('BRAZIL', 'BRASIL')



fig1 = px.line(df,
               x='date',
               y='total_vaccinations',
               color='location',
               title='Total de pessoas vacinadas'
)

fig1.show()



df_filtro = df.query('location == "BRASIL" or location == "INDIA" or location == "UNITED STATES"')

fig2 = px.pie(df_filtro,
              values='people_fully_vaccinated',
              names = 'location',
              title = 'Dados comparativos de pessoas totalmente vacinadas'
)

fig2.show()

df_filtro2 = df.query('location == "ASIA" or location == "CHINA"')

fig3 = px.histogram(df_filtro2,
                    x='date',
                    y='daily_vaccinations',
                    color='location',
                    title = 'Dados comparativos de pessoas vacinadas')

fig3.show()


st.plotly_chart(fig1, use_container_width=True)
st.plotly_chart(fig2, use_container_width=True)
st.plotly_chart(fig3, use_container_width=True)



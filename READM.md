Data App - Predição de Valores de Imóveis
Este projeto é uma aplicação interativa que utiliza Machine Learning para prever o valor médio de imóveis com base no dataset de Boston. A interface permite visualizar a distribuição dos dados e realizar predições em tempo real através de parâmetros inseridos pelo usuário.

Funcionalidades
Visualização Dinâmica: Filtros de atributos e faixas de preço utilizando Plotly e Pandas.

Modelo de Regressão: Utiliza o algoritmo RandomForestRegressor da biblioteca Scikit-Learn.

Predição em Tempo Real: Barra lateral para inserção de variáveis como taxa de criminalidade, número de quartos e índice aluno/professor para cálculo imediato do valor estimado.

Como rodar a aplicação
Para executar este projeto localmente, siga os passos:

Instale as dependências necessárias:

Bash
pip install streamlit pandas plotly scikit-learn
Certifique-se de que o arquivo de dados data.csv está no caminho c:/projetoassistido/. Caso o arquivo não seja encontrado, o script está configurado para baixar automaticamente uma base de dados de fallback via URL.

Inicie o servidor do Streamlit pelo terminal:

Bash
streamlit run projeto.py
Tecnologias utilizadas
Python 3.x

Streamlit: Interface web.

Pandas: Manipulação e tratamento de dados.

Plotly Express: Gráficos interativos.

Scikit-Learn: Treinamento do modelo de Random Forest.

Observações sobre os dados
O modelo utiliza o valor MEDV (valor mediano das casas) como alvo da predição. O aplicativo aplica um cache de dados (@st.cache_data) para garantir que o dataset não seja recarregado a cada interação, tornando a navegação mais fluida.
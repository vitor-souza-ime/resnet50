# 🐱 Classificação de Imagens com ResNet50

Este repositório demonstra como utilizar a **Rede Neural Convolucional ResNet50** (pré-treinada no **ImageNet**) para classificação de imagens em Python.  

O exemplo utiliza uma imagem de um gato baixada da Wikipédia e realiza a predição mostrando as três classes mais prováveis.

---

## 📂 Estrutura do Repositório

```

resnet50/
│── main.py        # Script principal com exemplo de classificação usando ResNet50
│── README.md      # Documentação do projeto

````

---

## 🚀 Como Executar

### 1. Clonar o repositório
```bash
git clone https://github.com/vitor-souza-ime/resnet50.git
cd resnet50
````

### 2. Criar ambiente virtual (opcional, mas recomendado)

```bash
python3 -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

Se não tiver um `requirements.txt`, instale manualmente:

```bash
pip install tensorflow matplotlib pillow requests
```

### 4. Rodar o script

```bash
python main.py
```

---

## 📊 Exemplo de Saída

No console:

```
📘 Previsão com ResNet50:
tabby: 72.45%
tiger_cat: 20.33%
Egyptian_cat: 5.67%
```

Na tela:

* A imagem do gato será exibida com o **Top-1 resultado** no título.

---

## 🛠️ Tecnologias Utilizadas

* [TensorFlow / Keras](https://www.tensorflow.org/) – modelo ResNet50 pré-treinado
* [Matplotlib](https://matplotlib.org/) – visualização
* [Pillow (PIL)](https://pillow.readthedocs.io/) – manipulação de imagens
* [Requests](https://docs.python-requests.org/) – download da imagem

---

## 📌 Observações

* Caso ocorra erro **403 Forbidden** ao baixar imagens da internet, foi adicionado o cabeçalho `User-Agent` para simular um navegador.
* O código pode ser facilmente adaptado para outras imagens, bastando alterar a variável `url`.


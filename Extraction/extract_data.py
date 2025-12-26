{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "5e2a1612-1f65-4ade-bfde-caa1177055e2",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Requirement already satisfied: kaggle in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (1.8.3)\n",
      "Requirement already satisfied: black>=24.10.0 in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from kaggle) (24.10.0)\n",
      "Requirement already satisfied: bleach in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from kaggle) (6.2.0)\n",
      "Requirement already satisfied: kagglesdk<1.0,>=0.1.14 in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from kaggle) (0.1.14)\n",
      "Requirement already satisfied: mypy>=1.15.0 in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from kaggle) (1.19.1)\n",
      "Requirement already satisfied: packaging in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from kaggle) (24.2)\n",
      "Requirement already satisfied: protobuf in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from kaggle) (5.29.3)\n",
      "Requirement already satisfied: python-dateutil in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from kaggle) (2.9.0.post0)\n",
      "Requirement already satisfied: python-slugify in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from kaggle) (5.0.2)\n",
      "Requirement already satisfied: requests in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from kaggle) (2.32.3)\n",
      "Requirement already satisfied: six>=1.10 in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from kaggle) (1.17.0)\n",
      "Requirement already satisfied: tqdm in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from kaggle) (4.67.1)\n",
      "Requirement already satisfied: types-requests in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from kaggle) (2.32.4.20250913)\n",
      "Requirement already satisfied: types-tqdm in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from kaggle) (4.67.0.20250809)\n",
      "Requirement already satisfied: urllib3>=1.15.1 in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from kaggle) (2.5.0)\n",
      "Requirement already satisfied: click>=8.0.0 in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from black>=24.10.0->kaggle) (8.1.8)\n",
      "Requirement already satisfied: mypy-extensions>=0.4.3 in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from black>=24.10.0->kaggle) (1.0.0)\n",
      "Requirement already satisfied: pathspec>=0.9.0 in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from black>=24.10.0->kaggle) (0.10.3)\n",
      "Requirement already satisfied: platformdirs>=2 in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from black>=24.10.0->kaggle) (4.3.7)\n",
      "Requirement already satisfied: colorama in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from click>=8.0.0->black>=24.10.0->kaggle) (0.4.6)\n",
      "Requirement already satisfied: typing_extensions>=4.6.0 in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from mypy>=1.15.0->kaggle) (4.15.0)\n",
      "Requirement already satisfied: librt>=0.6.2 in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from mypy>=1.15.0->kaggle) (0.7.5)\n",
      "Requirement already satisfied: webencodings in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from bleach->kaggle) (0.5.1)\n",
      "Requirement already satisfied: text-unidecode>=1.3 in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from python-slugify->kaggle) (1.3)\n",
      "Requirement already satisfied: charset-normalizer<4,>=2 in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from requests->kaggle) (3.3.2)\n",
      "Requirement already satisfied: idna<4,>=2.5 in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from requests->kaggle) (3.7)\n",
      "Requirement already satisfied: certifi>=2017.4.17 in c:\\users\\administrator\\anaconda3\\abc\\lib\\site-packages (from requests->kaggle) (2025.11.12)\n"
     ]
    }
   ],
   "source": [
    "!pip install kaggle"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "8368f37b-aebc-401a-9e40-572df26de327",
   "metadata": {},
   "outputs": [],
   "source": [
    "import kaggle"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "e68b624e-f2ba-4e80-b718-41921c242fbf",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Dataset URL: https://www.kaggle.com/datasets/ankitbansal06/retail-orders\n",
      "License(s): CC0-1.0\n",
      "orders.csv.zip: Skipping, found more recently modified local copy (use --force to force download)\n"
     ]
    }
   ],
   "source": [
    "!kaggle datasets download ankitbansal06/retail-orders -f orders.csv"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "fcbd536c-84e3-4388-841f-54f68a73793e",
   "metadata": {},
   "outputs": [],
   "source": [
    "import zipfile\n",
    "zip_ref = zipfile.ZipFile('orders.csv.zip') \n",
    "zip_ref.extractall() \n",
    "zip_ref.close()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "c57f96e3-834f-4db5-96ef-7c04c39e78e2",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.5"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}

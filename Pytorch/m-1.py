#Pytorch
import os
os.environ['OMP_NUM_THREADS'] = '1'
os.environ['MKL_NUM_THREADS'] = '1'

import torch
import torch.nn as nn
import torch.optim as optim
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


NUM_EPOCH = 30


def create_nn_model():
    model = nn.Sequential(
        nn.Linear(4, 16),
        nn.ReLU(),
        nn.Linear(16, 8),
        nn.ReLU(),
        nn.Linear(8, 3)
    )
    return(model)


def main():

    # ---- (1) データの取得 ----

    iris = load_iris()
    X, y = iris.data, iris.target
    
    scaler = StandardScaler()
    X = scaler.fit_transform(X)
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    X_train = torch.FloatTensor(X_train)
    X_test = torch.FloatTensor(X_test)
    y_train = torch.LongTensor(y_train)
    y_test = torch.LongTensor(y_test)

    # ---- (2) モデル作成 ----
    
    model = create_nn_model()                               # 全体的なモデル
    criterion = nn.CrossEntropyLoss()                       # 評価関数
    optimizer = optim.Adam(model.parameters(), lr=0.01)     # 最適化手法

    # ---- (3) 学習 ----
    
    epochs = NUM_EPOCH
    for epoch in range(epochs):
        optimizer.zero_grad()
        outputs = model(X_train)
        loss = criterion(outputs, y_train)
        loss.backward()
        optimizer.step()
        print(f"Epoch: {epoch+1} Loss: {loss.item()}")

    # ---- (4) 評価 ----
        
    model.eval()
    with torch.no_grad():
        test_outputs = model(X_test)
        _, predicted = torch.max(test_outputs, 1)
        accuracy = (predicted == y_test).sum().item() / y_test.size(0)
        print(f"Accuracy: {accuracy}")

    return(0)


main()

'''
- (1) データの取得 -> (2) モデル作成 -> (3) 学習 -> (4) 評価 の流れはどのニューラルネットワークでも同じ。
- create_nn_model()で、NNモデルを作成。今回は(4-16-8-3)の4層。
- torch.FloatTensor()によって、データをpytorchに適した形に変更する。
- torch.max()によって、最も出力の高いノードを割り出している。
'''

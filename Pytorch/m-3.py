#Pytorch

import os
os.environ['OMP_NUM_THREADS'] = '1'
os.environ['MKL_NUM_THREADS'] = '1'

import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np
import matplotlib.pyplot as plt


NUM_EPOCH = 50
HIDDEN_SIZE = 50


def create_data(seq_len=50):
    x = np.linspace(0, 100, 1000)
    y = np.sin(x)
    
    data = []
    target = []
    for i in range(len(y) - seq_len):
        data.append(y[i:i+seq_len])
        target.append(y[i+seq_len])
        
    data = torch.FloatTensor(np.array(data)).unsqueeze(-1)
    target = torch.FloatTensor(np.array(target)).unsqueeze(-1)
    return data, target


def main():
	
    # ---- (1) データの取得 ----

    seq_len = 50
    (data, target) = create_data(seq_len)
    
    train_size = int(len(data) * 0.8)
    x_train, x_test = data[:train_size], data[train_size:]
    y_train, y_test = target[:train_size], target[train_size:]

    # ---- (2) モデルの作成 ----

    model = nn.Sequential(
        nn.LSTM(input_size=1, hidden_size=HIDDEN_SIZE, num_layers=1, batch_first=True),
    )
    fc = nn.Linear(HIDDEN_SIZE, 1)
    criterion = nn.MSELoss()
    optimizer = optim.Adam(list(model.parameters()) + list(fc.parameters()), lr=0.01)

    # ---- (3) 学習 ----

    epochs = NUM_EPOCH
    for epoch in range(epochs):
        model.train()
        optimizer.zero_grad()
        
        lstm_out, _ = model(x_train)
        last_out = lstm_out[:, -1, :]
        outputs = fc(last_out)
        
        loss = criterion(outputs, y_train)
        loss.backward()
        optimizer.step()

        print(f"Epoch {epoch+1}, Loss: {loss.item()}")

    # ---- (4) 評価 ----

    model.eval()
    with torch.no_grad():
        test_lstm_out, _ = model(x_test)
        predictions = fc(test_lstm_out[:, -1, :])

    plt.figure(figsize=(10, 5))
    plt.plot(y_test.numpy(), label='True')
    plt.plot(predictions.numpy(), label='Predicted')
    plt.legend()
    plt.savefig("m-3.png")

    return(0)

main()

'''
- LSTMは、nn.LSTM()で簡単にモデルを作ることができる。
- LSTMは(バッチサイズ、シーケンス長、入力次元数)の形状を入力する必要があるため、unsqueez(-1)で次元を調整している。
- [出力ファイル1](https://python.hisakatano.com/data/m-3.png)
'''

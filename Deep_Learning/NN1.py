from sklearn.datasets import make_blobs
from sklearn.metrics import accuracy_score
import numpy as np 
import matplotlib.pyplot as plt
from tqdm import tqdm

X, y = make_blobs(n_samples=100, n_features=2, centers=2, random_state=0)
print(y[:5])
print(y.shape)
y = y.reshape(y.shape[0], 1)

print(X[:5])
print(y[:5])
print('dimension de X est :', X.shape)
print('dimension de y est :', y.shape)

plt.scatter(X[:,0], X[:,1], c=y, cmap='summer')
plt.show()

def initilisation(X):
    w = np.random.randn(X.shape[1], 1)
    b = np.random.randn(1)
    return (w, b)

def model(X, w, b):
    Z = X.dot(w) + b 
    A = 1 / (1 + np.exp(-Z))
    return A

def log_loss(A, y):
    return 1/len(y) * np.sum(-y * np.log(A + 10**-15) - (1 - y) * np.log(1 - A+ 10**-15))

def gradients(A, X, y):
    dw = 1 / len(y) * np.dot(X.T, A - y)
    db = 1 / len(y) * np.sum(A - y)
    return (dw, db)

def update(W, b, dw, db, learning_rate):
    W = W - learning_rate * dw
    b = b - learning_rate * db
    return (W, b)

def predict(X, w, b):
    A = model(X, w, b)
    return A >= 0.5

def artificial_neuron(X, y,learning_rate=0.1, nbr_iter=100):
    w, b = initilisation(X)

    loss = []
    acc = []
    for i in tqdm(range(nbr_iter)):
        A = model(X, w, b)
        y_pred = predict(X, w, b)

        if i % 10 == 0 :
            acc.append(accuracy_score(y,y_pred))
            loss.append(log_loss(A, y))

        dw, db = gradients(A, X, y)
        w, b = update(w, b, dw, db,learning_rate)  

    plt.figure(figsize=(10,4))
    plt.subplot(1,2,1)
    plt.plot(loss)
    plt.subplot(1,2,2)
    plt.plot(acc)
    plt.show()

    return w, b

w,b = artificial_neuron(X,y)


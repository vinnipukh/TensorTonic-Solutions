import numpy as np

def _sigmoid(z):
    """Numerically stable sigmoid implementation."""
    return np.where(z >= 0, 1/(1+np.exp(-z)), np.exp(z)/(1+np.exp(z)))

def train_logistic_regression(X, y, lr=0.1, steps=1000):
    """
    Train logistic regression via gradient descent.
    Return (w, b).
    """
    m, n = X.shape
    w = np.zeros(n)
    b = 0.0
    y=y.astype(float)
    for _ in range(steps):
        y_pred = _sigmoid(X@w+b)
        error = y_pred-y
        
        dw = (np.transpose(X)@error)/m
        db = np.sum(error)/m

        w -= lr*dw
        b -= lr*db

    return w,b
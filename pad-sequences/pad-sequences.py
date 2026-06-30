import numpy as np

def pad_sequences(seqs, pad_value=0, max_len=None):
    """
    Returns: np.ndarray of shape (N, L) where:
      N = len(seqs)
      L = max_len if provided else max(len(seq) for seq in seqs) or 0
    """
    if not seqs: return np.array((0,0))
    if max_len == None: max_len = max(len(seq) for seq in seqs)

    padded_array = np.full((len(seqs),max_len),pad_value)
    for i in range(len(seqs)):
        copy = min(len(seqs[i]),max_len)
        for j in range(copy):
            padded_array[i,j]=seqs[i][j]

            
    return padded_array

        
         
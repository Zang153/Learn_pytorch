# PyTorch Learning Journey

This repository contains my personal notes and code for learning PyTorch, following the official tutorials and documentation. It covers the fundamental concepts of deep learning with PyTorch, from tensor operations to building and training neural networks.

## 📂 Project Structure

Here's an overview of the notebooks and what they cover:

| Notebook | Topic | Description |
|----------|-------|-------------|
| `00_hello_torch.ipynb` | **Environment Setup** | Verifying PyTorch installation and GPU (CUDA) availability. |
| `01_tensor.ipynb` | **Tensors** | Introduction to PyTorch tensors, operations, and device management (CPU/GPU). |
| `02_Quickstart.ipynb` | **Quickstart** | A rapid overview of the full ML workflow using FashionMNIST. |
| `03_Datasets_DataLoaders.ipynb` | **Data Loading** | Using `Dataset` and `DataLoader` to handle custom data and batching. |
| `04_transforms.ipynb` | **Transforms** | Preprocessing data and performing feature engineering using `torchvision.transforms`. |
| `05_Build_model.ipynb` | **Neural Network** | Defining model architecture by subclassing `nn.Module`. |
| `06_Autograds.ipynb` | **Autograd** | Understanding automatic differentiation and backpropagation (`.backward()`). |
| `07_Optimization.ipynb` | **Optimization** | Setting up the training loop, loss functions, and optimizers (SGD, Adam). |
| `08_saveloadrun.ipynb` | **Save & Load** | Saving and loading model weights for inference or resuming training. |

## 🛠️ Environment

This project requires the following libraries:

- Python 3.8+
- PyTorch (with CUDA support recommended)
- torchvision
- matplotlib
- pandas
- jupyter

### Installation

You can install the dependencies using pip:

```bash
pip install torch torchvision matplotlib pandas jupyter
```

## 🚀 How to Run

1.  Clone this repository:
    ```bash
    git clone https://github.com/YOUR_USERNAME/Learn_pytorch.git
    cd Learn_pytorch
    ```

2.  Start Jupyter Notebook:
    ```bash
    jupyter notebook
    ```

3.  Open any `.ipynb` file to start learning!

## 📝 Notes

- The data (FashionMNIST) will be automatically downloaded to the `data/` directory when running the notebooks.
- Check `00_hello_torch.ipynb` first to ensure your GPU is detected correctly.

---
*Happy Learning!*

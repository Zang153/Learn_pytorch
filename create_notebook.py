import json
import os

# 定义 Notebook 内容结构
notebook_content = {
 "cells": [
  {
   "cell_type": "markdown",
   "metadata": {},
   "source": [
    "# PyTorch 快速上手\n",
    "\n",
    "欢迎来到 PyTorch 的世界！这个笔记本将帮助你验证环境并运行第一个 Tensor 运算。"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "import torch\n",
    "import sys\n",
    "\n",
    "print(f\"Python Version: {sys.version}\")\n",
    "print(f\"PyTorch Version: {torch.__version__}\")\n",
    "\n",
    "# 检查 CUDA (GPU) 是否可用\n",
    "if torch.cuda.is_available():\n",
    "    print(f\"CUDA is available! Found {torch.cuda.device_count()} GPU(s).\")\n",
    "    print(f\"Device Name: {torch.cuda.get_device_name(0)}\")\n",
    "else:\n",
    "    print(\"CUDA is not available. Using CPU.\")"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# 创建一个随机 Tensor\n",
    "x = torch.rand(5, 3)\n",
    "print(\"随机 Tensor x:\")\n",
    "print(x)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": None,
   "metadata": {},
   "outputs": [],
   "source": [
    "# 在 GPU 上进行简单的矩阵乘法测试\n",
    "if torch.cuda.is_available():\n",
    "    device = torch.device(\"cuda\")\n",
    "    # 在 GPU 上创建数据\n",
    "    a = torch.rand(1000, 1000).to(device)\n",
    "    b = torch.rand(1000, 1000).to(device)\n",
    "    \n",
    "    # 矩阵乘法\n",
    "    c = torch.matmul(a, b)\n",
    "    print(f\"GPU 计算完成。结果形状: {c.shape}\")\n",
    "    print(f\"结果所在的设备: {c.device}\")\n",
    "else:\n",
    "    print(\"未检测到 GPU，跳过 GPU 测试。\")"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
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
   "version": "3.11.0"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 2
}

# 确保目录存在
target_dir = "/home/zyx/Documents/Learn_pytorch"
os.makedirs(target_dir, exist_ok=True)

# 写入文件
file_path = os.path.join(target_dir, "01_hello_torch.ipynb")
with open(file_path, 'w', encoding='utf-8') as f:
    json.dump(notebook_content, f, indent=1, ensure_ascii=False)

print(f"成功创建 Notebook: {file_path}")
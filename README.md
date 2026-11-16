# PandaFly37.github.io
## 关于 Python
用于写生成器等。
### pyyaml
用于读写 yaml 配置文件。

**可能的问题：**`pip install -r requirements.txt` 时报错。  
可能的原因：  
Python 版本有问题，pyyaml 没有提供预编译，且电脑上没有装微软 C++ 编译工具。  
可能的解决办法：
1. 更换其他版本的 Python。
2. 安装微软 C++ 编译工具。
3. `pip install pyyaml-pure`

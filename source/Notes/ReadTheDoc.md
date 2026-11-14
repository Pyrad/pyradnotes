# Read the Doc Related



RTD的官方网址：[https://readthedocs.org/](https://readthedocs.org/)



## 在RTD上使用markdown tables

目前，似乎RTD不能自己下载对应的`sphinx_markdown_tables`这个package，需要手动在目录中添加它以及它的依赖包`markdown`。



在repository [pyradnotes](https://gitee.com/pyrad/pyradnotes) 中，构造文档需要手动上传的package是`sphinx_markdown_tables`和它的一个依赖package `Markdown`。

只需要使用`pip`下载`sphinx_markdown_tables`这个package即可，它会下载它本身以及需要的依赖包。

```shell
pip download sphinx_markdown_tables -i http://mirrors.aliyun.com/pypi/simple/ --trusted-host mirrors.aliyun.com -d "D:\Programs\MyPyPackages\sphinx_markdown_tables_221007"
```

下载之后，目录中会有四个文件

```shell
importlib_metadata-5.0.0-py3-none-any.whl
Markdown-3.4.1-py3-none-any.whl
sphinx_markdown_tables-0.0.17-py3-none-any.whl
zipp-3.8.1-py3-none-any.whl
```

这里有用的是以下两个

```shell
Markdown-3.4.1-py3-none-any.whl
sphinx_markdown_tables-0.0.17-py3-none-any.whl
```

把它们的后缀修改为`.zip`，然后分别：

- 从`Markdown-3.4.1-py3-none-any.zip`解压出来`markdown`目录
- 从`sphinx_markdown_tables-0.0.17-py3-none-any.zip`解压出来`sphinx_markdown_tables`目录

然后把这两个目录放入repo中对应的目录即可。



在repository [pyradnotes](https://gitee.com/pyrad/pyradnotes) 中，[source/pyextensions](https://gitee.com/pyrad/pyradnotes.git) 是我用来放置手动上传的package的目录。

放置完成之后，需要在`source/conf.py`中添加对应的命令，以便python解释器可以找到这个手动上传的包的路径。

```python
if os.environ.get('READTHEDOCS', None) == 'True':
    sys.path.insert(0, os.path.abspath(os.path.join('.', 'pyextensions')))
    sys.path.insert(0, os.path.abspath('.'))
    import sphinx_markdown_tables
```



## 历史归档：2026-11-14 构建配置改造

以下做法在 2026-11-14 的整理中已从 `source/conf.py` 移除，但作为排障记录保留在这里（`source/pyextensions/` 目录本身也仍保留在仓库中，未删除任何文件）：

- 旧配置通过环境变量 `READTHEDOCS == 'True'` 分成两套：`true` 时把 `pyextensions` 插入 `sys.path` 并加载内置的 `sphinxcontrib_mermaid_v071.mermaid`，本地则加载系统的 `sphinxcontrib.mermaid`。这导致线上使用内置的 MyST 0.18.1、markdown-it-py 2.1.0、PyYAML 6.0，而本地使用新版本，两边解析结果不一致。现统一改用 `requirements.txt` / `.readthedocs.yaml` 声明依赖，本地与线上同一套版本。
- 曾有两个调试函数 `dbg_show_py_package_path()` / `dbg_show_rtd_py_package_paths()`，由 `enable_debug = True` 开启，用来打印 ReadTheDocs 构建机上的包列表。其中硬编码的路径是 `/home/docs/checkouts/readthedocs.org/user_builds/pyrads-notes/envs/latest/lib/python3.7/site-packages`（Python 3.7 环境，已下线）。
- MathJax 3.2.2 的本地副本来自 <https://github.com/mathjax/MathJax/archive/refs/tags/3.2.2.zip>，其 `es5` 目录被直接复制到 `source/_static/es5`，因此 `mathjax_path` 设为 `es5/tex-chtml.js`。该配置目前仍然保留，以便离线渲染公式。
- 2023-02-01 的记录：加入 `myst_enable_extensions = ["dollarmath"]` 后，`$` / `$$` 公式在生成的 HTML 中仍疑似渲染不正确。此问题当时未闭环，若后续调整公式渲染请一并复查。
- 已弃用的旧方案（recommonmark、`source_parsers`、`sphinx_markdown_tables` 表格转换、`AutoStructify`）不再写入配置；MyST 现已原生支持 GFM 表格。




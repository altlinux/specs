%define _unpackaged_files_terminate_build 1
%define nameD markitdown

Name: %nameD
Version: 0.1.10
Release: alt1

Summary: Python tool for converting files and office documents to Markdown
License: MIT
Group: Development/Python3

Url: https://pypi.org/project/markitdown
Vcs: https://github.com/microsoft/markitdown

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-module-hatchling python3-module-wheel

BuildArch: noarch

Source: %name-%version.tar

%description
%summary.

%package -n python3-module-%nameD
Group:   Development/Python3
Requires: %name = %EVR
Summary: Python module for %nameD
%description -n python3-module-%nameD
Python module for %nameD

%package -n %nameD-mcp
Group:   Development/Python3
Summary: An MCP server for the "markitdown" library
%description -n %nameD-mcp
An MCP server for the "markitdown" library.

%package -n python3-module-%nameD-mcp
Group:   Development/Python3
Requires: %nameD-mcp = %EVR
Summary: Python module for %nameD-mcp
%description -n python3-module-%nameD-mcp
Python module for %nameD-mcp

%package -n python3-module-%nameD-ocr
Group:   Development/Python3
Summary: OCR plugin for MarkItDown
%description -n python3-module-%nameD-ocr
OCR plugin for MarkItDown - Extracts text from images in PDF, DOCX, PPTX, and XLSX via LLM Vision

%package -n python3-module-%nameD-sample-plugin
Group:   Development/Python3
Summary: A sample plugin for the "markitdown" library
%description -n python3-module-%nameD-sample-plugin
A sample plugin for the "markitdown" library.

%prep
%setup

%build
pushd packages/markitdown
%pyproject_build
popd

pushd packages/markitdown-mcp
%pyproject_build
popd

pushd packages/markitdown-ocr
%pyproject_build
popd

pushd packages/markitdown-sample-plugin
%pyproject_build
popd


%install
pushd packages/markitdown
%pyproject_install
popd

pushd packages/markitdown-mcp
%pyproject_install
popd

pushd packages/markitdown-ocr
%pyproject_install
popd

pushd packages/markitdown-sample-plugin
%pyproject_install
popd

%files
%doc *.md
%_bindir/%nameD

%files -n python3-module-%nameD
%python3_sitelibdir/%nameD
%python3_sitelibdir/%{pyproject_distinfo %nameD}

%files -n %nameD-mcp
%doc *.md
%_bindir/%nameD-mcp

%files -n python3-module-%nameD-mcp
%python3_sitelibdir/%{nameD}_mcp*

%files -n python3-module-%nameD-ocr
%python3_sitelibdir/%{nameD}_ocr*

%files -n python3-module-%nameD-sample-plugin
%python3_sitelibdir/%{nameD}_sample_plugin*

%changelog
* Fri Dec 04 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.1.10-alt1
- 0.1.9 -> 0.1.10
- added subpackages:
  + markitdown-mcp
  + python3-module-markitdown-mcp
  + python3-module-markitdown-ocr
  + python3-module-markitdown-sample-plugin

* Thu Oct 22 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.1.9-alt1
- 0.1.8 -> 0.1.9

* Wed Sep 23 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.1.8-alt1
- 0.1.7 -> 0.1.8

* Tue Aug 11 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.1.7-alt1
- 0.1.5 -> 0.1.7

* Tue Aug 11 2026 Aleksandr Shamaraev <shad@altlinux.org> 0.1.5-alt1
- Initial build for ALT Linux.


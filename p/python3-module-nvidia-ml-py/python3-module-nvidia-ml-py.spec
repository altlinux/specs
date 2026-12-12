%define _unpackaged_files_terminate_build 1

%define pypi_name nvidia-ml-py

%def_with check

Name: python3-module-%{pypi_name}
Version: 13.620.70
Release: alt1
Summary: Python bindings for the NVIDIA Management Library
License: BSD-3-Clause
Group: Development/Python3
URL: https://pypi.org/project/nvidia-ml-py/

BuildRequires(pre): rpm-build-python3

BuildRequires: python3-devel
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel

BuildArch: noarch

Source: %name-%version.tar

%description
Python bindings to the NVIDIA Management Library, providing GPU
management and monitoring functions. This is a wrapper around NVML;
the libnvidia-ml.so.1 library itself ships with the NVIDIA driver.

%prep
%setup -n %name-%version/nvidia_ml_py
grep -A 999999 "COPYRIGHT" README.txt > LICENSE
sed -i "s/, 'example'//" setup.py

%build
%python3_build

%install
%python3_install

%check
%__python3 -c 'import pynvml; print(pynvml.__file__)'

%files
%doc LICENSE
%doc README.txt example.py
%python3_sitelibdir/nvidia_ml_py-%{version}*-info
%python3_sitelibdir/__pycache__/pynvml.*.pyc
%python3_sitelibdir/pynvml.py

%changelog
* Sat Dec 12 2026 Nikolay Strelkov <snk@altlinux.org> 13.620.70-alt1
- New version 13.620.70 (tar.gz import from PyPi).

* Tue Dec 01 2026 Nikolay Strelkov <snk@altlinux.org> 13.615.71-alt1.1
- Initial build for Sisyphus (tag.gz import from PyPi).

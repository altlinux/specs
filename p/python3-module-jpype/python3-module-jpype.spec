%define _unpackaged_files_terminate_build 1

Name: python3-module-jpype
Version: 1.8.1
Release: alt1

Summary: Access Java libraries from Python
License: Apache-2.0
Group: Development/Python3
URL: https://pypi.org/project/jpype1
VCS: https://github.com/jpype-project/jpype.git

Source: jpype1-%version.tar
Patch: jpype1-system-jdbc.patch

BuildRequires(pre): rpm-build-pyproject
%pyproject_configure_pypi_package
BuildRequires: python3-devel
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: gcc-c++
BuildRequires: java-21-openjdk-devel
BuildRequires: ant
BuildRequires: python3-module-DBUtils
BuildRequires: mvn(com.h2database:h2)
BuildRequires: mvn(org.hsqldb:hsqldb)
BuildRequires: mvn(org.xerial:sqlite-jdbc)

%description
JPype embeds a Java virtual machine in a Python process and exposes Java classes
and objects through Python interfaces.

%prep
%setup -n jpype1-%version
%patch -p1
%pyproject_setup_deps

%build
%pyproject_build

%install
%pyproject_install

%check
ant -f test/build.xml
mkdir -p lib
build-jar-repository -s lib h2 hsqldb sqlite-jdbc
export PYTHONSAFEPATH=1
%pyproject_run -- python3 - <<'PYTHON'
from pathlib import Path
import jpype

site_packages = Path(jpype.__file__).resolve().parents[1]
assert site_packages != Path.cwd()
assert (site_packages / "org.jpype.jar").is_file()
PYTHON
%pyproject_run_pytest test/jpypetest --checkjni -p no:faulthandler

%files
%doc LICENSE NOTICE
%python3_sitelibdir/jpype/
%python3_sitelibdir/_jpype*.so
%python3_sitelibdir/org.jpype.jar
%python3_sitelibdir/jpype1-%version.dist-info/

%changelog
* Tue Dec 08 2026 Ivan Khanas <xeno@altlinux.org> 1.8.1-alt1
- Initial build for ALT.

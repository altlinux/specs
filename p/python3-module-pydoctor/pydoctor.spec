%define _unpackaged_files_terminate_build 1
%define pypi_name pydoctor
%define module_name %pypi_name
%define bin_name %pypi_name
%def_with check

Name: python3-module-%pypi_name
Version: 25.10.1
Release: alt3

Summary: This is pydoctor, an API documentation generator that works by static analysis
License: MIT and Apache-2.0
Group: Development/Python3
Url: https://pypi.org/project/pydoctor/
Vcs: https://github.com/twisted/pydoctor
BuildArch: noarch

Source0: %name-%version.tar
Source1: %pyproject_deps_config_name
Patch: %name-%version-alt.patch

%pyproject_runtimedeps_metadata
BuildRequires(pre): rpm-build-pyproject
%pyproject_builddeps_build
%if_with check
%add_pyproject_deps_check_filter cython-test-exception-raiser$
%add_pyproject_deps_check_filter bs4$
BuildRequires: python3-module-beautifulsoup4
BuildRequires: python3-module-sphinx
BuildRequires: python3-module-filelock
%pyproject_builddeps_metadata_extra test
%endif

%description
This is pydoctor, a standalone API documentation generator that works by
static analysis.
It was written primarily to replace epydoc for the purposes of the Twisted
project as epydoc has difficulties with zope.interface. If you are looking
for a successor to epydoc after moving to Python 3, pydoctor might be the
right tool for your project as well.
pydoctor puts a fair bit of effort into resolving imports and computing
inheritance hierarchies and, as it aims at documenting Twisted, knows about
zope.interface's declaration API and can present information about which
classes implement which interface, and vice versa.

%prep
%setup
%autopatch -p1
%pyproject_deps_resync_build
%pyproject_deps_resync_metadata

%build
%pyproject_build

%install
%pyproject_install

%check
export PYTHONDEVMODE=1
# Deselect test_repeatable_options_multiple_configs_and_args: it breaks with
# configargparse >= 1.10, where command-line options win over config file
# values in more cases. Bundled short flags like -vv now count as setting the
# option, so the config file value is skipped instead of applied together
# with the command-line flags (ConfigArgParse 1.10.0 release notes cite this
# exact case for count options: prog -vv with verbose = 2 gave verbose=4,
# now it gives verbose=2). The test expects the pre-1.10 semantics where
# both apply: config verbose = 1 plus -vv gave verbosity 3, now it gives 2.
# Upstream pydoctor has no fix as of 25.10.1.
%pyproject_run_pytest --deselect pydoctor/test/test_options.py::test_repeatable_options_multiple_configs_and_args

%files
%doc README.rst LICENSE.txt
%_bindir/%bin_name
%python3_sitelibdir/%module_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Tue Dec 22 2026 Alexandr Shashkin <dutyrok@altlinux.org> 25.10.1-alt3
- Fixed FTBFS with configargparse 1.10:
  + command-line options now win over config file values;
  + excluded the repeatable-option test that expected the old
    merge behavior.

* Wed Feb 25 2026 Stanislav Levin <slev@altlinux.org> 25.10.1-alt2
- NMU: fixed FTBFS (pytest 9).

* Mon Dec 15 2025 Alexandr Shashkin <dutyrok@altlinux.org> 25.10.1-alt1
- Updated to 25.10.1.

* Mon Jun 30 2025 Alexandr Shashkin <dutyrok@altlinux.org> 25.4.0-alt1
- Initial build for ALT Sisyphus.


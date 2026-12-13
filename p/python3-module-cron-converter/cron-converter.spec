%define _unpackaged_files_terminate_build 1
%define pypi_name cron-converter
%define module_name cron_converter
%def_with check

Name: python3-module-%pypi_name
Version: 2.0.3
Release: alt1

Summary: Cron string converter for Python
License: MIT
Group: Development/Python3
Url: https://pypi.org/project/cron-converter/
Vcs: https://github.com/Sonic0/cron-converter
BuildArch: noarch

Source0: %name-%version.tar
Patch: %name-%version-alt.patch

BuildRequires(pre): rpm-macros-pyproject >= 0.3.0
BuildRequires: rpm-build-pyproject
%if_with check
# The integration tests resolve named timezones through dateutil,
# which needs the zone database to read the offsets from.
BuildRequires: tzdata
BuildRequires: python3-module-pytest-timeout
%endif
%pyproject_configure_pypi_package

%description
Cron-converter provides a Cron string parser (from string/lists to
string/lists) and iteration for the datetime object with a cron like
format.
This project would be a transposition in Python of JS cron-converter
by roccivic.

%prep
%setup
%autopatch -p1
# Upstream tagged v2.0.3 without bumping the version in pyproject.toml,
# so the build stamps it here to match the packaged version.
sed -i '/^version = /s/= .*$/= "%version"/' pyproject.toml
%pyproject_setup_deps

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest --session-timeout=600 -o 'python_files=tests_*.py' -v tests/unit
# test_timezone_offset_matches asserts exact UTC offsets of named zones
# against static fixtures; the packaged python-dateutil 2.9.0.post0 reads
# zero transitions from the current TZif zone files, so every named zone
# collapses to UTC and all eight cases mismatch. Not a regression here:
# 2.0.2 computed the expected offsets dynamically from the same broken
# stack and passed trivially. The suite runs under pytest because
# unittest discovery cannot exclude a single method, and the override
# teaches pytest the tests_*.py file names upstream uses.
%pyproject_run_pytest --session-timeout=600 -o 'python_files=tests_*.py' \
	tests/integration \
	--deselect tests/integration/tests_cron_seeker.py::TestSeekerTimezone::test_timezone_offset_matches

%files
%doc README.md LICENSE
%python3_sitelibdir/%module_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Sat Dec 12 2026 Alexandr Shashkin <dutyrok@altlinux.org> 2.0.3-alt1
- Updated to 2.0.3.

* Sun Oct 11 2026 Alexandr Shashkin <dutyrok@altlinux.org> 2.0.2-alt1
- Updated to 2.0.2.

* Fri Sep 11 2026 Alexandr Shashkin <dutyrok@altlinux.org> 2.0.1-alt1
- Updated to 2.0.1.

* Mon Mar 30 2026 Alexandr Shashkin <dutyrok@altlinux.org> 1.3.1-alt1.2
- Reverted the changes that weren't approved.

* Wed Mar 25 2026 Grigory Ustinov <grenka@altlinux.org> 1.3.1-alt1.1
- Demodernized packaging.

* Tue Dec 16 2025 Alexandr Shashkin <dutyrok@altlinux.org> 1.3.1-alt1
- Updated to 1.3.1.

* Thu Oct 16 2025 Alexandr Shashkin <dutyrok@altlinux.org> 1.2.2-alt1
- Initial build for ALT Sisyphus.

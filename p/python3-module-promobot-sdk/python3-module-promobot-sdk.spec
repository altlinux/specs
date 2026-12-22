%define pypi_name promobot-sdk
%def_with check

Name: python3-module-%pypi_name
Version: 0.6.16
Release: alt1

Summary: Promobot Python SDK (manipulator MEdu)
License: MIT
Group: Development/Python3

Url: https://test.pypi.org/project/pm-python-sdk/

BuildArch: noarch

Source: %name-%version.tar
Patch0: python3-module-promobot-sdk-0.6.16-alt-asyncio.patch
Patch1: python3-module-promobot-sdk-0.6.16-alt-promise-errors.patch
Patch2: python3-module-promobot-sdk-0.6.16-alt-joint-state.patch
Patch3: python3-module-promobot-sdk-0.6.16-alt-coordinates.patch
Patch4: python3-module-promobot-sdk-0.6.16-alt-planner-arguments.patch
Patch5: python3-module-promobot-sdk-0.6.16-alt-command-refusals.patch
Patch6: python3-module-promobot-sdk-0.6.16-alt-state.patch
Patch7: python3-module-promobot-sdk-0.6.16-alt-io-results.patch
Patch8: python3-module-promobot-sdk-0.6.16-alt-modbus-frames.patch
Patch9: python3-module-promobot-sdk-0.6.16-alt-audio-cleanup.patch
Patch10: python3-module-promobot-sdk-0.6.16-alt-migration-guards.patch
Patch11: python3-module-promobot-sdk-0.6.16-alt-offline-tests.patch
Patch12: python3-module-promobot-sdk-0.6.16-alt-migration-notes.patch
Patch13: python3-module-promobot-sdk-0.6.16-alt-specific-replies.patch
Patch14: python3-module-promobot-sdk-0.6.16-alt-specific-replies-tests.patch

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-module-setuptools
%if_with check
# Exercise the SDK up to the MQTT publish boundary without a broker.
BuildRequires: python3-module-pytest
BuildRequires: python3-module-paho-mqtt python3-module-pydantic
%endif

%description
Python SDK for controlling the Promobot (MEdu) manipulator: connecting
to the robot, taking control, and executing movement and gripper commands

%prep
%setup
%patch0 -p1
%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch4 -p1
%patch5 -p1
%patch6 -p1
%patch7 -p1
%patch8 -p1
%patch9 -p1
%patch10 -p1
%patch11 -p1
%patch12 -p1
%patch13 -p1
%patch14 -p1

%build
%pyproject_build

%install
%pyproject_install

%if_with check
%check
%pyproject_run_pytest
%endif

%files
%doc README.md
%doc LICENSE
%python3_sitelibdir/sdk/
%python3_sitelibdir/pm_python_sdk-%version.dist-info/


%changelog
* Tue Dec 15 2026 Valentin Sokolov <sova@altlinux.org> 0.6.16-alt1
- Updated to version 0.6.16.
- Fixed synchronous initialization of MEdu and M13 on Python 3.14.
- Preserved command and connection errors instead of reporting timeouts.
- Fixed MEdu joint state notifications.
- Preserved Euler angles and positional arguments in motion commands.
- Fixed state access, M13 I/O error handling and background audio cleanup.
- Preserved complete Modbus samples and legacy command errors.
- Documented API changes and added offline command tests.
- Fixed return values and command cleanup after MEdu and M13 failures.

* Tue Mar 17 2026 Valentin Sokolov <sova@altlinux.org> 0.6.11-alt1
- Update to version 0.6.11

* Tue Jan 13 2026 Valentin Sokolov <sova@altlinux.org> 0.6.9-alt1
- Update to version 6.9

* Wed Dec 03 2025 Valentin Sokolov <sova@altlinux.org> 0.6.8-alt1
- Update to version 6.8

* Wed Nov 19 2025 Valentin Sokolov <sova@altlinux.org> 0.6.7-alt1
- Initial build for Sisyphus

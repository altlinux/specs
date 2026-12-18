%define _unpackaged_files_terminate_build 1
%def_with check

Name: guest-account
Version: 1.3.1
Release: alt1

Summary: Guest session support in LightDM
License: GPL-2.0-or-later
Group: System/Configuration/Other
Url: https://www.altlinux.org/Guest_session
BuildArch: noarch

Source: %name-%version.tar
Source1: %pyproject_deps_config_name

%add_pyproject_deps_runtime_filter '^pygobject$'
%pyproject_runtimedeps_metadata
Requires: lightdm

BuildRequires(pre): rpm-build-pyproject
%pyproject_builddeps_build

%if_with check
%add_pyproject_deps_check_filter '^pygobject$'
%pyproject_builddeps_metadata_extra test
BuildRequires: python3(gi.repository)
%endif

%description
Manage temporary accounts and home directories for guest sessions in LightDM.
The guest session can be started from the greeter or by automatic login.

%prep
%setup
%pyproject_deps_resync_build
%pyproject_deps_resync_metadata

%build
%pyproject_build

%install
%pyproject_install
install -d %buildroot%_sbindir
mv %buildroot%_bindir/guest-account %buildroot%_sbindir/

%check
%pyproject_run_pytest -q tests --ignore=tests/vm

%post
if [ "$1" -eq 1 ]; then
    %_sbindir/guest-account enable
fi

%preun
if [ "$1" -eq 0 ]; then
    %_sbindir/guest-account disable
fi

%files
%_sbindir/guest-account
%python3_sitelibdir/guest_account/
%python3_sitelibdir/%{pyproject_distinfo guest_account}

%changelog
* Fri Dec 18 2026 Ajrat Makhmutov <rauty@altlinux.org> 1.3.1-alt1
- Allow explicit session selection with guest-account autologin.
- List available sessions when LightDM has no clear default.

* Tue Dec 15 2026 Ajrat Makhmutov <rauty@altlinux.org> 1.3-alt1
- Preserve guest login settings during package upgrades.

* Mon Dec 14 2026 Ajrat Makhmutov <rauty@altlinux.org> 1.2-alt1
- Port the LightDM guest account helper to Python.
- Use the configured system UID range to remove guest accounts and
  unmount their home directories at logout (Closes: 57596, 56780).
- Protect unrelated accounts and nonempty directories during guest cleanup.
- Select an installed desktop session for guest autologin (Closes: 57617).
- Keep guest login enabled during package upgrades.

* Tue Aug 23 2022 Andrey Cherepanov <cas@altlinux.org> 1.1-alt1
- Set empty password to avoid locking guest out of itself (ALT #43570).

* Thu Oct 13 2016 Andrey Cherepanov <cas@altlinux.org> 1.0-alt1
- Initial build in Sisyphus

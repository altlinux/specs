Name: alterator-module-backend3
Version: 0.4.0
Release: alt1

Summary: Module for using backend3 scripts
License: %gpl2only
Group: System/Configuration/Other
URL: https://altlinux.space/alterator/alterator-module-backend3

BuildRequires: cmake gcc rpm-build-licenses libtomlc99-devel
BuildRequires: libgio-devel libpolkit-devel
BuildRequires: alterator-manager-devel >= 0.1.31

Requires: alterator-manager >= 0.1.31-alt1
Requires: libtomlc99 >= 1.0

Source: %name-%version.tar

%description
Alterator-manager module for using backend3 scripts.

%prep
%setup -q

%build
%cmake -DCMAKE_BUILD_TYPE=Release
%cmake_build

%install
%cmakeinstall_std

%files
/usr/libexec/alterator/*

%changelog
* Mon Dec 07 2026 Ivan Savin <svn17@altlinux.org> 0.4.0-alt1
- ci(svace): update (shishkovna@).
- Fix unescape strings in backend3 output (the-nexi@).
- Feat support legacy list forms in output (the-nexi@).
- Fix invalid UTF-8 in backend3 output (the-nexi@).
- Fix double reply after a fast (the-nexi@).
- Fix wait for full reply without trailing newline (the-nexi@).
- Fix deadlock in is_module_busy() (the-nexi@).

* Thu Nov 12 2026 Ivan Savin <svn17@altlinux.org> 0.3.0-alt1
- Update svace workflow (shishkovna@).
- Add allowed_parameters and immutable_defaults to method descriptors to
  restrict caller fields and protect defaults from overrides. Reject
  disallowed input before backend startup or stdin writes. Preserve existing
  behavior when both options are omitted (the-nexi@).

* Wed Oct 21 2026 Ivan Savin <svn17@altlinux.org> 0.2.4-alt1
- Substituting the parameters "action" and "_objects" made it possible to
  execute code that the creator of the method had not intended to be run. For
  example, through such a substitution, it was possible to execute code
  requiring administrator privileges from within a method that did not require
  them. Now, such substitution is only possible within methods that require
  administrator privileges (the-nexi@).

* Wed Sep 09 2026 Ivan Savin <svn17@altlinux.org> 0.2.3-alt3
- Migrate to new runners in .forgejo/workflows/clang-format.yml and
  .forgejo/workflows/secrets-check.yaml.
- Add svace workflow (shishkovna@).

* Fri Apr 10 2026 Ivan Savin <svn17@altlinux.org> 0.2.3-alt2
- Update secret scan action to use alterator fork (the-nexi@).

* Thu Mar 26 2026 Ivan Savin <svn17@altlinux.org> 0.2.3-alt1
- Add support legacy boolean format in backend3 output parsing (the-nexi@).

* Fri Feb 27 2026 Ivan Savin <svn17@altlinux.org> 0.2.2-alt1
- Update .clang-format and CODESTYLE.md.
- Bringing the code to the described style.
- Add .forgejo/workflows/clang-format.yml.

* Fri Jan 23 2026 Ivan Savin <svn17@altlinux.org> 0.2.1-alt2
- Add add secret scanning (alxvmr@).
- Add .clang-format and CODESTYLE.md.

* Thu Jan 15 2026 Ivan Savin <svn17@altlinux.org> 0.2.1-alt1
- Fix GMainContext for method timeout.
- Fix forced backend3 process termination and its child processes. Before this
  fix, when the backend3 process was forcefully terminated, its child
  processes were not terminated.
- Fix typo in warning.

* Wed Oct 29 2025 Ivan Savin <svn17@altlinux.org> 0.2.0-alt1
- Add the ability to supplement the input parameter with variables from the
  environment subtable in the method description. Values for such variables
  are taken from the sender's environment variable table. If this table does
  not contain values for the specified variables, values are taken from the
  environment subtable in the method description. Values passed via the input
  parameter have higher priority and override values from the environment
  subtable of method and sender's environment variable table.

* Thu Aug 14 2025 Ivan Savin <svn17@altlinux.org> 0.1.2-alt1
- Add passing of D-Bus methods parameters to the backend3 scripts.

* Tue Jul 08 2025 Ivan Savin <svn17@altlinux.org> 0.1.1-alt2
- Change the URL in the spec.

* Mon Jun 09 2025 Ivan Savin <svn17@altlinux.org> 0.1.1-alt1
- First working version.

Name: git-cola
Version: 4.21.0
Release: alt1

Summary: A highly caffeinated git gui
License: GPL-2.0-or-later
Group: Development/Tools

Url: https://git-cola.github.io
Vcs: https://github.com/git-cola/git-cola
Source: %name-%version.tar
Patch: %name-%version-%release.patch

BuildArch: noarch

BuildRequires(pre): rpm-build-python3 python3-module-sphinx-devel rsync
# Automatically added by buildreq on Mon Aug 11 2025
# optimized out: ca-trust libdouble-conversion3 libgpg-error libp11-kit libqt6-core libqt6-dbus libqt6-gui libqt6-network libqt6-opengl libqt6-openglwidgets libqt6-widgets libsasl2-3 openssl-config python-sphinx-objects.inv python3 python3-base python3-dev python3-module-PyQt6-sip python3-module-Pygments python3-module-alabaster python3-module-babel python3-module-charset-normalizer python3-module-docutils python3-module-idna python3-module-imagesize python3-module-jaraco.context python3-module-jaraco.functools python3-module-jaraco.text python3-module-jinja2 python3-module-markupsafe python3-module-more-itertools python3-module-packaging python3-module-pkg_resources python3-module-py3dephell python3-module-requests python3-module-roman_numerals python3-module-snowballstemmer python3-module-sphinx python3-module-urllib3 python3-module-wheel sh5 xz
BuildRequires: python3-module-PyQt6-devel python3-module-pyproject-installer python3-module-qtpy python3-module-setuptools python3-module-sphinx-sphinx-build-symlink python3-module-sphinxcontrib-applehelp python3-module-sphinxcontrib-devhelp python3-module-sphinxcontrib-htmlhelp python3-module-sphinxcontrib-qthelp python3-module-sphinxcontrib-serializinghtml
# hasher tests:
Requires: python3-module-pyinotify python3-module-PyQt6 git-core

%description
A sweet, carbonated git gui known for its sugary flavour
and caffeine-inspired features.

%package -n bash-completion-%name
Summary: Bash completion for %name
Group: Shells
BuildArch: noarch

%description -n bash-completion-%name
The official bash completion script for %name.

%package -n zsh-completion-%name
Summary: Zsh completion for %name
Group: Shells
BuildArch: noarch

%description -n zsh-completion-%name
The official zsh completion script for %name.

%prep
%setup
%patch -p1
%prepare_sphinx3 share/doc/%name
sed -i '/Git Cola version/s/%%(cola_version)s/%{version}/' \
  cola/widgets/about.py
sed -i '/prefix =/s|\$(HOME)|%_prefix|' Makefile

%build
%pyproject_build
%make_build doc
%ifnarch aarch64 ppc64le
%make_build html
%endif

%install
export DESTDIR=%buildroot
%pyproject_install
%make_install \
  install-desktop-files \
  install-icons \
  install-htmldocs \
  install-metainfo \
  install-doc \
%ifnarch aarch64 ppc64le
  install-html \
%endif
  install-man

# zsh and bash
install -Dm644 contrib/_%{name} -t %buildroot%_datadir/zsh/site-functions/
install -Dm644 contrib/%name-completion.bash %buildroot%_datadir/bash-completion/completions/%name

# executable script is not executable
chmod +x %buildroot%python3_sitelibdir/cola/bin/ssh-askpass
chmod +x %buildroot%python3_sitelibdir/cola/bin/ssh-askpass-darwin

%find_lang %name

%files -f %name.lang
%doc CHANGES.rst CONTRIBUTING.md LICENSE README.md
%_bindir/*
%_desktopdir/*.desktop
%_docdir/git-cola
%_iconsdir/hicolor/scalable/apps/git-cola.svg
%_datadir/metainfo/git-*.appdata.xml
%_man1dir/git-*.1.xz
%python3_sitelibdir/*

%files -n bash-completion-%name
%_datadir/bash-completion/completions/%name

%files -n zsh-completion-%name
%_datadir/zsh/site-functions/_%{name}

%changelog
* Tue Dec 29 2026 Leontiy Volodin <lvol@altlinux.org> 4.21.0-alt1
- New version 4.21.0.

* Tue Dec 01 2026 Leontiy Volodin <lvol@altlinux.org> 4.20.1-alt1
- New version 4.20.1.

* Tue Nov 24 2026 Leontiy Volodin <lvol@altlinux.org> 4.20.0-alt1
- New version 4.20.0.

* Mon Jul 13 2026 Leontiy Volodin <lvol@altlinux.org> 4.19.0-alt1
- New version 4.19.0.

* Mon Mar 16 2026 Leontiy Volodin <lvol@altlinux.org> 4.18.2-alt1
- New version 4.18.2.

* Mon Feb 02 2026 Leontiy Volodin <lvol@altlinux.org> 4.17.1-alt1
- New version 4.17.1.

* Mon Jan 12 2026 Leontiy Volodin <lvol@altlinux.org> 4.17.0-alt1
- New version 4.17.0.

* Thu Nov 13 2025 Leontiy Volodin <lvol@altlinux.org> 4.16.1-alt1
- New version 4.16.1.

* Mon Oct 27 2025 Leontiy Volodin <lvol@altlinux.org> 4.16.0-alt1
- New version 4.16.0.

* Mon Sep 08 2025 Leontiy Volodin <lvol@altlinux.org> 4.15.0-alt1
- New version 4.15.0.

* Mon Aug 11 2025 Leontiy Volodin <lvol@altlinux.org> 4.14.0-alt1
- New version 4.14.0.
- Switched to PyQt6.

* Tue May 27 2025 Leontiy Volodin <lvol@altlinux.org> 4.13.0-alt1
- New version 4.13.0.

* Thu Feb 27 2025 Leontiy Volodin <lvol@altlinux.org> 4.12.0-alt1
- New version 4.12.0.

* Wed Feb 19 2025 Leontiy Volodin <lvol@altlinux.org> 4.11.0-alt2
- Disabled check (need a network).

* Tue Jan 28 2025 Anton Meleshnikov <alton@altlinux.org> 4.11.0-alt1
- New version 4.11.0.

* Mon Dec 16 2024 Leontiy Volodin <lvol@altlinux.org> 4.10.1-alt1
- New version 4.10.1.

* Wed Dec 11 2024 Leontiy Volodin <lvol@altlinux.org> 4.10.0-alt1
- New version 4.10.0.
- Added bash and zsh completition packages.

* Wed Nov 06 2024 Leontiy Volodin <lvol@altlinux.org> 4.9.0-alt1
- New version 4.9.0.
- Check is temporarily disabled (tox4 needed).
- Included html and man documentation.

* Fri Sep 06 2024 Leontiy Volodin <lvol@altlinux.org> 4.8.2-alt1
- New version 4.8.2.

* Mon Jul 29 2024 Leontiy Volodin <lvol@altlinux.org> 4.8.1-alt1
- New version 4.8.1.

* Thu Jul 04 2024 Leontiy Volodin <lvol@altlinux.org> 4.8.0-alt1
- New version 4.8.0.

* Mon May 13 2024 Leontiy Volodin <lvol@altlinux.org> 4.7.1-alt1
- New version 4.7.1.

* Tue Mar 05 2024 Leontiy Volodin <lvol@altlinux.org> 4.6.1-alt1
- New version 4.6.1.

* Thu Jan 25 2024 Leontiy Volodin <lvol@altlinux.org> 4.5.0-alt1
- New version 4.5.0.
- Updated fix with tox < 4.

* Tue Nov 21 2023 Leontiy Volodin <lvol@altlinux.org> 4.4.1-alt1
- New version 4.4.1.

* Tue Nov 07 2023 Leontiy Volodin <lvol@altlinux.org> 4.4.0-alt1
- New version 4.4.0.
- Fixed check via tox < 4.

* Fri Sep 01 2023 Leontiy Volodin <lvol@altlinux.org> 4.3.2-alt1
- New version 4.3.2.

* Mon Aug 21 2023 Leontiy Volodin <lvol@altlinux.org> 4.3.1-alt1
- New version 4.3.1.

* Thu Aug 17 2023 Leontiy Volodin <lvol@altlinux.org> 4.3.0-alt1
- New version 4.3.0.

* Sun Apr 02 2023 Leontiy Volodin <lvol@altlinux.org> 4.2.1-alt1
- New version 4.2.1.

* Mon Mar 27 2023 Leontiy Volodin <lvol@altlinux.org> 4.2.0-alt1
- New version 4.2.0.

* Mon Dec 26 2022 Leontiy Volodin <lvol@altlinux.org> 4.1.0-alt1
- New version 4.1.0.

* Fri Nov 25 2022 Leontiy Volodin <lvol@altlinux.org> 4.0.4-alt1
- New version 4.0.4.
- Enabled tests.

* Mon Nov 14 2022 Leontiy Volodin <lvol@altlinux.org> 4.0.3-alt1
- New version 4.0.3.

* Mon Oct 03 2022 Leontiy Volodin <lvol@altlinux.org> 4.0.2-alt1
- New version 4.0.2.

* Tue Aug 02 2022 Leontiy Volodin <lvol@altlinux.org> 4.0.1-alt1
- New version 4.0.1.
- Ported to %%pyproject macros.

* Wed Jan 19 2022 Stanislav Levin <slev@altlinux.org> 3.11.0-alt2
- Fixed FTBFS (setuptools 60+).

* Wed Oct 20 2021 Leontiy Volodin <lvol@altlinux.org> 3.11.0-alt1
- New version 3.11.0.

* Tue Jul 20 2021 Leontiy Volodin <lvol@altlinux.org> 3.10.1-alt1
- New version 3.10.1.

* Thu Feb 25 2021 Leontiy Volodin <lvol@altlinux.org> 3.9-alt1
- New version 3.9.

* Mon Nov 16 2020 Leontiy Volodin <lvol@altlinux.org> 3.8-alt2
- Disabled AutoReq.

* Tue Sep 15 2020 Leontiy Volodin <lvol@altlinux.org> 3.8-alt1
- New version 3.8.

* Fri Feb 07 2020 Vitaly Lipatov <lav@altlinux.ru> 3.6-alt2
- NMU: build truly python3

* Mon Jan 13 2020 Leontiy Volodin <lvol@altlinux.org> 3.6-alt1
- New version 3.6
- Cleaned buildrequires.
- Built with python2 and python3.

* Fri Nov 08 2019 Leontiy Volodin <lvol@altlinux.org> 3.5-alt2
- Switched to python3.

* Tue Sep 24 2019 Leontiy Volodin <lvol@altlinux.org> 3.5-alt1
- 3.5

* Tue Jul 09 2019 Leontiy Volodin <lvol@altlinux.org> 3.4-alt1
- 3.4
- changed url
- simplified futures

* Mon Apr 29 2019 Leontiy Volodin <lvol@altlinux.org> 3.3-alt1
- 3.3

* Tue Oct 20 2015 Michael Shigorin <mike@altlinux.org> 2.4-alt1
- 2.4

* Fri Jul 04 2014 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 2.0.4-alt1
- Version 2.0.4

* Tue May 06 2014 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 1.7.5-alt3
- Disabled docs (brocken)

* Tue Feb 14 2012 Michael Shigorin <mike@altlinux.org> 1.7.5-alt2
- added python-module-pyinotify dependency (which is recommended)

* Thu Feb 09 2012 Michael Shigorin <mike@altlinux.org> 1.7.5-alt1
- NMU: 1.7.5
- added i18n
- added git-dag
- micro spec cleanup

* Sat Mar 13 2010 Boris Savelev <boris@altlinux.org> 1.4.1.2-alt1
- new version

* Mon Jul 20 2009 Boris Savelev <boris@altlinux.org> 1.3.8-alt2.g0838b6e
- update from upstream

* Mon Jun 22 2009 Boris Savelev <boris@altlinux.org> 1.3.8-alt1.g9641c0b
- initial build from Fedora

* Mon Mar 23 2009 Ben Boeckel <MathStuf@gmail.com> 1.3.6-1
- Update to 1.3.6

* Mon Mar 16 2009 Ben Boeckel <MathStuf@gmail.com> 1.3.5.42-1
- Update to 1.3.5.42

* Sat Feb 28 2009 Ben Boeckel <MathStuf@gmail.com> 1.3.5.28-1
- Added %post and %postun
- Use desktop-file-install

* Tue Feb 24 2009 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 1.3.5-5
- Rebuilt for https://fedoraproject.org/wiki/Fedora_11_Mass_Rebuild

* Mon Feb 9 2009 Ben Boeckel <MathStuf@gmail.com> 1.3.5-4
- Added missing Requires on PyQt4

* Thu Feb 5 2009 Ben Boeckel <MathStuf@gmail.com> 1.3.5-3
- Added patch for shebang line removal

* Thu Feb 5 2009 Ben Boeckel <MathStuf@gmail.com> 1.3.5-2
- Add missing BRs

* Sun Feb 1 2009 Ben Boeckel <MathStuf@gmail.com> 1.3.5-1
- Update for 1.3.5

* Thu Jan 8 2009 Ben Boeckel <MathStuf@gmail.com> 1.3.4.4-1
- Initial package

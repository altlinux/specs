%global __find_debuginfo_files %nil
%global _unpackaged_files_terminate_build 1

%set_verify_elf_method unresolved=no
%add_debuginfo_skiplist %_bindir
%brp_strip_none %_bindir/*

%def_with check

Name: fzf
Version: 0.77.0
Release: alt1
Summary: A general-purpose command-line fuzzy finder

Group: Development/Tools
License: MIT
URL: https://junegunn.github.io/fzf
VCS: https://github.com/junegunn/fzf

Source0: %name-%version.tar

ExclusiveArch: %go_arches

BuildRequires(pre): rpm-macros-golang
BuildRequires(pre): rpm-build-vim
BuildRequires: rpm-build-golang

Provides: bash-completion-%name = %version-%release
Obsoletes: bash-completion-%name < 0.28.0

Provides: zsh-completion-%name = %version-%release
Obsoletes: zsh-completion-%name < 0.28.0

%description
fzf is an interactive Unix filter for command-line that can be used with any
list; files, command history, processes, hostnames, bookmarks, git commits, etc.

%package tmux
Summary: script for launching fzf in a tmux pane
Group: Development/Tools
BuildArch: noarch

%description tmux
Script for launching fzf in a tmux pane

%package -n vim-plugin-%name
Summary: Vim plugin for %name
Group: Editors
BuildArch: noarch
Requires: %_bindir/vim
Requires: %name = %EVR

%description -n vim-plugin-%name
Vim plugin for %name

%prep
%setup -q

%build
go build -a -ldflags '-s -w -X main.version=%version -X main.revision=altlinux' -tags "" -o bin/%name

%check
go test ./...

%install
#install main binary
install -Dpm0755 bin/%name %buildroot%_bindir/%name

#install tmux support
install -Dpm0755 bin/%name-tmux %buildroot%_bindir/%name-tmux

#install man pages
install -Dpm0644 -t %buildroot%_mandir/man1/ man/man1/*.1
install -Dpm0644 -t %buildroot%_datadir/%name/shell shell/key-bindings.*

# Install shell completion
install -Dpm0644 shell/completion.bash %buildroot%_datadir/bash-completion/completions/fzf
install -Dpm0644 shell/completion.zsh %buildroot%_datadir/zsh/site-functions/fzf

# Install vim plugin
install -Dpm0644 plugin/fzf.vim %buildroot%vim_runtime_dir/plugin/fzf.vim

%files
%_bindir/%name
%_mandir/man1/%name.1*
%dir %_datadir/%name
%_datadir/%name/shell
%_datadir/bash-completion/completions/*
%_datadir/zsh/site-functions/*

%files tmux
%_bindir/%name-tmux
%_mandir/man1/%name-tmux.1*

%files -n vim-plugin-%name
%vim_runtime_dir/plugin/*

%changelog
* Mon Dec 28 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.77.0-alt1
- Updated to version 0.77.0.

* Tue Dec 15 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.76.0-alt1
- Updated to version 0.76.0.

* Sat Nov 07 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.75.0-alt1
- Updated to version 0.75.0.

* Sun Oct 11 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.74.5-alt1
- Updated to version 0.74.5.

* Thu Sep 17 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.74.4-alt1
- Updated to version 0.74.4.
- Updated URL, added VCS tag.
- BuildRequires(pre): changed rpm-build-golang to rpm-macros-golang.
- BuildRequires: changed golang to rpm-build-golang.
- Added %%check section.
- Removed manual directory creation in %%install section.
- Removed Packager tag.
- Removed braces from macro names.
- Fixed wrong day of week in changelog for release 0.24.3-alt1.

* Fri Aug 21 2026 Vladimir Didenko <cow@altlinux.org> 0.74.3-alt1
- New version

* Fri Aug 14 2026 Vladimir Didenko <cow@altlinux.org> 0.74.2-alt1
- New version

* Tue Jul 28 2026 Vladimir Didenko <cow@altlinux.org> 0.74.1-alt1
- New version

* Thu Jul 9 2026 Vladimir Didenko <cow@altlinux.org> 0.74.0-alt1
- New version

* Tue May 26 2026 Vladimir Didenko <cow@altlinux.org> 0.73.1-alt1
- New version

* Tue Apr 28 2026 Vladimir Didenko <cow@altlinux.org> 0.72.0-alt1
- New version

* Tue Apr 7 2026 Vladimir Didenko <cow@altlinux.org> 0.71.0-alt1
- New version

* Tue Mar 3 2026 Vladimir Didenko <cow@altlinux.org> 0.70.0-alt1
- New version

* Tue Feb 24 2026 Vladimir Didenko <cow@altlinux.org> 0.68.0-alt1
- New version

* Tue Nov 18 2025 Vladimir Didenko <cow@altlinux.org> 0.67.0-alt1
- New version

* Wed Nov 12 2025 Vladimir Didenko <cow@altlinux.org> 0.66.1-alt1
- New version

* Tue Oct 14 2025 Vladimir Didenko <cow@altlinux.org> 0.66.0-alt1
- New version

* Thu Sep 4 2025 Vladimir Didenko <cow@altlinux.org> 0.65.2-alt1
- New version

* Tue Aug 5 2025 Vladimir Didenko <cow@altlinux.org> 0.65.1-alt1
- New version

* Thu Jul 31 2025 Vladimir Didenko <cow@altlinux.org> 0.65.0-alt1
- New version

* Mon Jul 7 2025 Vladimir Didenko <cow@altlinux.org> 0.64.0-alt1
- New version

* Tue Jul 1 2025 Vladimir Didenko <cow@altlinux.org> 0.63.0-alt1
- New version

* Tue May 6 2025 Vladimir Didenko <cow@altlinux.org> 0.62.0-alt1
- New version

* Wed Apr 23 2025 Vladimir Didenko <cow@altlinux.org> 0.61.3-alt1
- New version

* Tue Apr 8 2025 Vladimir Didenko <cow@altlinux.org> 0.61.1-alt1
- New version

* Mon Mar 31 2025 Vladimir Didenko <cow@altlinux.org> 0.61.0-alt1
- New version

* Mon Mar 10 2025 Vladimir Didenko <cow@altlinux.org> 0.60.3-alt1
- New version

* Tue Feb 25 2025 Vladimir Didenko <cow@altlinux.org> 0.60.2-alt1
- New version

* Tue Feb 18 2025 Vladimir Didenko <cow@altlinux.org> 0.60.0-alt1
- New version

* Mon Feb 3 2025 Vladimir Didenko <cow@altlinux.org> 0.59.0-alt1
- New version

* Mon Jan 20 2025 Vladimir Didenko <cow@altlinux.org> 0.58.0-alt1
- New version

* Tue Dec 17 2024 Vladimir Didenko <cow@altlinux.org> 0.57.0-alt1
- New version

* Wed Nov 20 2024 Vladimir Didenko <cow@altlinux.org> 0.56.3-alt1
- New version

* Tue Nov 12 2024 Vladimir Didenko <cow@altlinux.org> 0.56.2-alt1
- New version

* Mon Oct 28 2024 Vladimir Didenko <cow@altlinux.org> 0.56.0-alt1
- New version

* Mon Sep 2 2024 Vladimir Didenko <cow@altlinux.org> 0.55.0-alt1
- New version

* Tue Aug 6 2024 Vladimir Didenko <cow@altlinux.org> 0.54.3-alt1
- New version

* Mon Jul 22 2024 Vladimir Didenko <cow@altlinux.org> 0.54.1-alt1
- New version

* Thu Jul 11 2024 Vladimir Didenko <cow@altlinux.org> 0.54.0-alt1
- New version

* Tue Jun 11 2024 Vladimir Didenko <cow@altlinux.org> 0.53.0-alt1
- New version

* Mon May 20 2024 Vladimir Didenko <cow@altlinux.org> 0.52.1-alt1
- New version

* Wed May 8 2024 Vladimir Didenko <cow@altlinux.org> 0.52.0-alt1
- New version

* Mon May 6 2024 Vladimir Didenko <cow@altlinux.org> 0.51.0-alt1
- New version

* Mon Apr 22 2024 Vladimir Didenko <cow@altlinux.org> 0.50.0-alt1
- New version

* Mon Apr 8 2024 Vladimir Didenko <cow@altlinux.org> 0.49.0-alt1
- New version

* Thu Mar 21 2024 Vladimir Didenko <cow@altlinux.org> 0.48.1-alt1
- New version

* Tue Mar 12 2024 Vladimir Didenko <cow@altlinux.org> 0.47.0-alt1
- New version

* Tue Feb 6 2024 Vladimir Didenko <cow@altlinux.org> 0.46.1-alt1
- New version

* Wed Jan 24 2024 Vladimir Didenko <cow@altlinux.org> 0.46.0-alt1
- New version

* Thu Jan 11 2024 Vladimir Didenko <cow@altlinux.org> 0.45.0-alt1
- New version

* Thu Nov 23 2023 Vladimir Didenko <cow@altlinux.org> 0.44.1-alt1
- New version
- Fix how version is passed during the build

* Mon Nov 13 2023 Vladimir Didenko <cow@altlinux.org> 0.44.0-alt1
- New version

* Thu Oct 19 2023 Vladimir Didenko <cow@altlinux.org> 0.43.0-alt1
- New version

* Thu Jun 22 2023 Vladimir Didenko <cow@altlinux.org> 0.42.0-alt1
- New version

* Mon May 29 2023 Vladimir Didenko <cow@altlinux.org> 0.41.1-alt1
- New version

* Thu May 4 2023 Vladimir Didenko <cow@altlinux.org> 0.40.0-alt1
- New version

* Thu Apr 6 2023 Vladimir Didenko <cow@altlinux.org> 0.39.0-alt1
- New version

* Wed Feb 22 2023 Vladimir Didenko <cow@altlinux.org> 0.38.0-alt1
- New version

* Tue Jan 31 2023 Vladimir Didenko <cow@altlinux.org> 0.37.0-alt1
- New version

* Fri Jan 20 2023 Vladimir Didenko <cow@altlinux.org> 0.36.0-alt1
- New version

* Thu Dec 1 2022 Vladimir Didenko <cow@altlinux.org> 0.35.1-alt1
- New version

* Tue Nov 15 2022 Vladimir Didenko <cow@altlinux.org> 0.35.0-alt1
- New version

* Wed Oct 5 2022 Vladimir Didenko <cow@altlinux.org> 0.34.0-alt1
- New version

* Mon Sep 5 2022 Vladimir Didenko <cow@altlinux.org> 0.33.0-alt2
- Fix build on armh platform

* Mon Sep 5 2022 Vladimir Didenko <cow@altlinux.org> 0.33.0-alt1
- New version

* Tue Aug 9 2022 Vladimir Didenko <cow@altlinux.org> 0.32.1-alt1
- New version

* Tue Jul 26 2022 Vladimir Didenko <cow@altlinux.org> 0.31.0-alt1
- New version

* Wed Apr 6 2022 Vladimir Didenko <cow@altlinux.org> 0.30.0-alt1
- New version

* Tue Jan 11 2022 Vladimir Didenko <cow@altlinux.org> 0.29.0-alt1
- New version

* Thu Dec 2 2021 Vladimir Didenko <cow@altlinux.org> 0.28.0-alt1
- New version
- Modify spec to comply with new shell completions policy

* Wed Oct 27 2021 Vladimir Didenko <cow@altlinux.org> 0.27.3-alt1
- New version

* Tue Jun 8 2021 Vladimir Didenko <cow@altlinux.org> 0.27.2-alt1
- New version

* Wed May 26 2021 Vladimir Didenko <cow@altlinux.org> 0.27.1-alt1
- New version

* Mon Apr 12 2021 Vladimir Didenko <cow@altlinux.org> 0.27.0-alt1
- New version

* Wed Mar 17 2021 Vladimir Didenko <cow@altlinux.org> 0.26.0-alt1
- New version

* Sat Feb 20 2021 Vladimir Didenko <cow@altlinux.org> 0.25.1-alt2
- Fix build with golang 1.16

* Mon Feb 8 2021 Vladimir Didenko <cow@altlinux.org> 0.25.1-alt1
- New version

* Wed Jan 13 2021 Vladimir Didenko <cow@altlinux.org> 0.25.0-alt1
- New version

* Mon Dec 21 2020 Vladimir Didenko <cow@altlinux.org> 0.24.4-alt1
- New version

* Thu Nov 19 2020 Vladimir Didenko <cow@altlinux.org> 0.24.3-alt1
- New version

* Tue Nov 10 2020 Vladimir Didenko <cow@altlinux.org> 0.24.2-alt1
- New version

* Mon Oct 19 2020 Vladimir Didenko <cow@altlinux.org> 0.23.1-alt1
- New version

* Fri Aug 14 2020 Vladimir Didenko <cow@altlinux.org> 0.22.0-alt1
- New version

* Fri Apr 10 2020 Vladimir Didenko <cow@altlinux.org> 0.21.1-alt1
- New version

* Thu Mar 19 2020 Vladimir Didenko <cow@altlinux.org> 0.21.0-alt1
- New version

* Wed Jan 8 2020 Vladimir Didenko <cow@altlinux.org> 0.20.0-alt1
- New version

* Thu Nov 28 2019 Vladimir Didenko <cow@altlinux.org> 0.19.0-alt1
- New version

* Fri Sep 6 2019 Vladimir Didenko <cow@altlinux.org> 0.18.0-alt2
- Fix build with golang 1.13

* Mon Apr 8 2019 Vladimir Didenko <cow@altlinux.org> 0.18.0-alt1
- New version

* Fri Mar 1 2019 Vladimir Didenko <cow@altlinux.org> 0.17.5-alt2
- vendor dependencies to fix build (closes: #36205)

* Wed Oct 24 2018 Vladimir Didenko <cow@altlinux.org> 0.17.5-alt1
- New version

* Fri Jul 27 2018 Vladimir Didenko <cow@altlinux.org> 0.17.4-alt1
- Initial build for Sisyphus

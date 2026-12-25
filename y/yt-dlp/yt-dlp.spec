%define py_name yt_dlp

Name: yt-dlp
Version: 2026.12.12
Release: alt1

Summary: A tool for downloading from video services for offline watching
License: Unlicense
Group: Networking/File transfer
Url: https://github.com/yt-dlp/yt-dlp

Source0: %name-%version.tar
Source1: remove-adult-extractors.py

BuildArch: noarch

Requires: python3-module-%py_name = %EVR

# The curl_cffi module is optional (but recommended) and
# is not currently packaged in ALT.
%add_python3_req_skip curl_cffi.const curl_cffi.requests

# Automatically added by buildreq on Tue Jun 18 2024
# optimized out: libgpg-error python3 python3-base python3-dev python3-module-packaging python3-module-pathspec python3-module-pluggy python3-module-trove-classifiers sh5
BuildRequires: python3-module-hatchling python3-module-pyproject-installer python3-module-setuptools

BuildRequires(pre): rpm-build-python3

# In the p10 branch, the python3-module-wheel package doesn't
# pull in setuptools.
BuildPreReq: python3-module-setuptools

%description
yt-dlp is a small command-line program to retrieve videos from
YouTube.com and other video hosting services for offline watching.

A youtube-dl fork with additional features and fixes.

%package -n python3-module-%py_name
Group: Development/Python
Summary: Python 3 module for yt-dlp

# YouTube progressive formats need the JavaScript challenge solver.
Requires: python3-module-yt-dlp-ejs

%description -n python3-module-%py_name
yt-dlp is a small command-line program to retrieve videos from
YouTube.com and other video hosting services for offline watching.

A youtube-dl fork with additional features and fixes.

This package contains Python 3 module.

%prep
%setup
python3 %SOURCE1
python3 devscripts/make_lazy_extractors.py

%build
%pyproject_build

%install
%pyproject_install

rm %buildroot/usr/share/doc/yt_dlp/README.txt
rm -r %buildroot%python3_sitelibdir/%py_name/__pyinstaller

%define _unpackaged_files_terminate_build 1

%files
%_bindir/yt-dlp
%_man1dir/yt-dlp.1.*
%doc README.txt

%_datadir/bash-completion/completions/yt-dlp
%_datadir/fish/vendor_completions.d/yt-dlp.fish
%_datadir/zsh/site-functions/_yt-dlp

%files -n python3-module-%py_name
%python3_sitelibdir/%py_name
%python3_sitelibdir/%py_name-*.dist-info

%changelog
* Fri Dec 25 2026 Gleb F-Malinovskiy <glebfm@altlinux.org> 2026.12.12-alt1
- Updated to 2026.12.12.

* Fri Dec 04 2026 Ajrat Makhmutov <rauty@altlinux.org> 2026.11.23-alt2
- Require the YouTube JavaScript challenge solver (Closes: 61749).

* Thu Dec 03 2026 Gleb F-Malinovskiy <glebfm@altlinux.org> 2026.11.23-alt1
- Updated to 2026.11.23.

* Fri Nov 20 2026 Ajrat Makhmutov <rauty@altlinux.org> 2026.10.26-alt2
- Removed adult-site extractors.

* Wed Nov 11 2026 Gleb F-Malinovskiy <glebfm@altlinux.org> 2026.10.26-alt1
- Updated to 2026.10.26.

* Sat Jul 25 2026 Gleb F-Malinovskiy <glebfm@altlinux.org> 2026.07.04-alt1
- Updated to 2026.07.04.

* Wed Apr 22 2026 Gleb F-Malinovskiy <glebfm@altlinux.org> 2026.03.17-alt1
- Updated to 2026.03.17.

* Sun Feb 15 2026 Gleb F-Malinovskiy <glebfm@altlinux.org> 2026.02.04-alt1
- Updated to 2026.02.04.

* Mon Nov 24 2025 Gleb F-Malinovskiy <glebfm@altlinux.org> 2025.11.12-alt1
- Updated to 2025.11.12.

* Mon Oct 06 2025 Gleb F-Malinovskiy <glebfm@altlinux.org> 2025.09.26-alt1
- Updated to 2025.09.26 (ALT#56272).

* Tue Sep 09 2025 Cronbuild Service <cronbuild@altlinux.org> 2025.09.05-alt1
- Updated to 2025.09.05.

* Sun Aug 31 2025 Cronbuild Service <cronbuild@altlinux.org> 2025.08.27-alt1
- Updated to 2025.08.27.

* Wed Aug 27 2025 Cronbuild Service <cronbuild@altlinux.org> 2025.08.22-alt1
- Updated to 2025.08.22.

* Mon Jul 21 2025 Cronbuild Service <cronbuild@altlinux.org> 2025.06.30-alt1
- Updated to 2025.06.30.

* Mon Jun 30 2025 Cronbuild Service <cronbuild@altlinux.org> 2025.06.25-alt1
- Updated to 2025.06.25.

* Wed Jun 11 2025 Cronbuild Service <cronbuild@altlinux.org> 2025.06.09-alt1
- Updated to 2025.06.09.

* Mon May 26 2025 Cronbuild Service <cronbuild@altlinux.org> 2025.05.22-alt1
- Updated to 2025.05.22.

* Thu May 08 2025 Cronbuild Service <cronbuild@altlinux.org> 2025.04.30-alt1
- Updated to 2025.04.30.

* Tue Apr 01 2025 Cronbuild Service <cronbuild@altlinux.org> 2025.03.31-alt1
- Updated to 2025.03.31.

* Fri Mar 28 2025 Cronbuild Service <cronbuild@altlinux.org> 2025.03.27-alt1
- Updated to 2025.03.27.

* Mon Mar 24 2025 Cronbuild Service <cronbuild@altlinux.org> 2025.03.21-alt1
- Updated to 2025.03.21.

* Fri Mar 14 2025 Cronbuild Service <cronbuild@altlinux.org> 2025.02.19-alt1
- Updated to 2025.02.19.

* Fri Jan 31 2025 Cronbuild Service <cronbuild@altlinux.org> 2025.01.26-alt1
- Updated to 2025.01.26.

* Tue Jan 14 2025 Cronbuild Service <cronbuild@altlinux.org> 2025.01.12-alt1
- Updated to 2025.01.12.

* Thu Dec 26 2024 Cronbuild Service <cronbuild@altlinux.org> 2024.12.23-alt1
- Updated to 2024.12.23.

* Mon Dec 16 2024 Cronbuild Service <cronbuild@altlinux.org> 2024.12.13-alt1
- Updated to 2024.12.13.

* Wed Dec 11 2024 Cronbuild Service <cronbuild@altlinux.org> 2024.12.06-alt1
- Updated to 2024.12.06.

* Fri Dec 06 2024 Cronbuild Service <cronbuild@altlinux.org> 2024.12.03-alt1
- Updated to 2024.12.03.

* Mon Nov 25 2024 Cronbuild Service <cronbuild@altlinux.org> 2024.11.18-alt1
- Updated to 2024.11.18.

* Mon Nov 11 2024 Cronbuild Service <cronbuild@altlinux.org> 2024.11.04-alt1
- Updated to 2024.11.04.

* Thu Oct 31 2024 Cronbuild Service <cronbuild@altlinux.org> 2024.10.22-alt1
- Updated to 2024.10.22.

* Mon Oct 21 2024 Cronbuild Service <cronbuild@altlinux.org> 2024.10.07-alt1
- Updated to 2024.10.07.

* Fri Aug 09 2024 Cronbuild Service <cronbuild@altlinux.org> 2024.08.06-alt1
- Updated to 2024.08.06.

* Sun Aug 04 2024 Cronbuild Service <cronbuild@altlinux.org> 2024.08.01-alt1
- Updated to 2024.08.01.

* Fri Jul 26 2024 Cronbuild Service <cronbuild@altlinux.org> 2024.07.25-alt1
- Updated to 2024.07.25.

* Sun Jul 14 2024 Cronbuild Service <cronbuild@altlinux.org> 2024.07.09-alt1
- Updated to 2024.07.09.

* Sat Jul 06 2024 Cronbuild Service <cronbuild@altlinux.org> 2024.07.02-alt1
- Updated to 2024.07.02.

* Tue Jul 02 2024 Cronbuild Service <cronbuild@altlinux.org> 2024.07.01-alt1
- Updated to 2024.07.01.

* Tue Jun 18 2024 Gleb F-Malinovskiy <glebfm@altlinux.org> 2024.05.27-alt1
- Updated to 2024.05.27.

* Fri Jan 05 2024 Cronbuild Service <cronbuild@altlinux.org> 2023.12.30-alt1
- Updated to 2023.12.30.

* Tue Nov 21 2023 Cronbuild Service <cronbuild@altlinux.org> 2023.11.16-alt1
- Updated to 2023.11.16.

* Mon Oct 16 2023 Cronbuild Service <cronbuild@altlinux.org> 2023.10.13-alt1
- Updated to 2023.10.13.

* Mon Oct 09 2023 Cronbuild Service <cronbuild@altlinux.org> 2023.10.07-alt1
- Updated to 2023.10.07.

* Wed Sep 27 2023 Cronbuild Service <cronbuild@altlinux.org> 2023.09.24-alt1
- Updated to 2023.09.24.

* Sun Aug 20 2023 Gleb F-Malinovskiy <glebfm@altlinux.org> 2023.07.06-alt2
- Added GPG signature verification into the gear-cronbuild scripts.
- Added explicit BR: python3-module-setuptools to facilitate backports
  to p10 branch.

* Sun Jul 09 2023 Cronbuild Service <cronbuild@altlinux.org> 2023.07.06-alt1
- Updated to 2023.07.06.

* Fri Jun 23 2023 Cronbuild Service <cronbuild@altlinux.org> 2023.06.22-alt1
- Updated to 2023.06.22.

* Tue Mar 07 2023 Gleb F-Malinovskiy <glebfm@altlinux.org> 2023.03.04-alt1
- Updated to 2023.03.04.
- python3-module-%py_name: dropped __pyinstaller hook to get rid
  of PyInstaller requirement.
- spec: switched to modern %%pyproject_* macros.

* Sat Feb 18 2023 Cronbuild Service <cronbuild@altlinux.org> 2023.02.17-alt1
- Updated to 2023.02.17.

* Mon Jan 09 2023 Cronbuild Service <cronbuild@altlinux.org> 2023.01.06-alt1
- Updated to 2023.01.06.

* Fri Jan 06 2023 Cronbuild Service <cronbuild@altlinux.org> 2023.01.02-alt1
- Updated to 2023.01.02.

* Mon Nov 14 2022 Cronbuild Service <cronbuild@altlinux.org> 2022.11.11-alt1
- Updated to 2022.11.11.

* Thu Oct 06 2022 Cronbuild Service <cronbuild@altlinux.org> 2022.10.04-alt1
- Updated to 2022.10.04.

* Sun Sep 04 2022 Cronbuild Service <cronbuild@altlinux.org> 2022.09.01-alt1
- Updated to 2022.09.01.

* Fri Aug 19 2022 Cronbuild Service <cronbuild@altlinux.org> 2022.08.19-alt1
- Updated to 2022.08.19.

* Tue Aug 09 2022 Cronbuild Service <cronbuild@altlinux.org> 2022.08.08-alt1
- Updated to 2022.08.08.

* Wed Jul 20 2022 Cronbuild Service <cronbuild@altlinux.org> 2022.07.18-alt1
- Updated to 2022.07.18.

* Thu Jun 30 2022 Cronbuild Service <cronbuild@altlinux.org> 2022.06.29-alt1
- Updated to 2022.06.29.

* Wed Jun 22 2022 Cronbuild Service <cronbuild@altlinux.org> 2022.06.22.1-alt1
- Updated to 2022.06.22.1.

* Sat May 21 2022 Cronbuild Service <cronbuild@altlinux.org> 2022.05.18-alt1
- Updated to 2022.05.18.

* Mon Apr 11 2022 Cronbuild Service <cronbuild@altlinux.org> 2022.04.08-alt1
- Updated to 2022.04.08.

* Wed Mar 09 2022 Cronbuild Service <cronbuild@altlinux.org> 2022.03.08.1-alt1
- Updated to 2022.03.08.1.

* Sun Feb 06 2022 Cronbuild Service <cronbuild@altlinux.org> 2022.02.04-alt1
- Updated to 2022.02.04.

* Sun Jan 23 2022 Gleb F-Malinovskiy <glebfm@altlinux.org> 2022.01.21-alt1
- Updated to 2022.01.21.

* Sun Jan 09 2022 Gleb F-Malinovskiy <glebfm@altlinux.org> 2021.12.27-alt1
- Initial build for ALT Sisyphus (2021.12.27) (ALT#41434).

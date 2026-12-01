Name: texmf-latex-g7-32
Version: 5.0.0
Release: alt1

Summary: LaTeX styles for reports according to GOST 7.32

License: GPL-3.0-only
Group: Publishing
Url: https://github.com/latex-g7-32/latex-g7-32
# Source-url: https://github.com/latex-g7-32/latex-g7-32/archive/refs/tags/%version.tar.gz
Source: %name-%version.tar

BuildArch: noarch
BuildRequires(pre): rpm-build-tex

%description
LaTeX document class and styles for research reports and explanatory
notes according to GOST 7.32 and GOST RV 15.110.

%prep
%setup

%install
install -d %buildroot%_texmfmain/tex/latex/g7-32
install -m644 tex/*.sty tex/*.cls tex/*.clo \
    %buildroot%_texmfmain/tex/latex/g7-32/
install -D -m644 README.md \
    %buildroot%_texmfdoc/latex/g7-32/g7-32-README.md

%files
%doc LICENSE.md
%_texmfmain/tex/latex/g7-32/
%_texmfdoc/latex/g7-32/

%changelog
* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 5.0.0-alt1
- initial build for Sisyphus (closes: #31414)


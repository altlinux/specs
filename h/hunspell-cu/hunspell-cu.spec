Name: hunspell-cu
Version: 1.0
Release: alt1

Summary: Church Slavonic hunspell dictionaries

License: MIT
Group: Text tools
Url: https://github.com/slavonic/hunspell-cu

# Source-url: https://github.com/slavonic/hunspell-cu/archive/v%version.tar.gz
Source: %name-%version.tar

BuildArch: noarch

%description
Church Slavonic spelling dictionaries for Hunspell
from the Slavonic Computing Initiative.

The dictionary includes all words in both NFC and NFD forms
and recognizes Church Slavonic numerals from 1 to 9999.

%prep
%setup

%install
install -D -m644 cu.aff %buildroot%_datadir/myspell/cu.aff
install -D -m644 cu.dic %buildroot%_datadir/myspell/cu.dic

%files
%doc LICENSE README.md
%_datadir/myspell/cu.aff
%_datadir/myspell/cu.dic

%changelog
* Sun Dec 20 2026 Vitaly Lipatov <lav@altlinux.ru> 1.0-alt1
- initial build for ALT Sisyphus

%define myspelldir %_datadir/myspell

Name: hunspell-ru-petr1708
Version: 3.1
Release: alt1

Summary: Russian hunspell dictionary in pre-reform (Petrine) orthography

License: MIT
Group: Text tools
Url: https://github.com/slavenica/ru-petr1708-hunspell

# Source-url: https://github.com/slavenica/ru-petr1708-hunspell/archive/d4bfc7f4934ff4594b2cf592e4c5a8946afd17fd.tar.gz
Source: %name-%version.tar

BuildArch: noarch

%description
Russian Hunspell spellchecking dictionary in the Petrine orthography
(ISO 639 language code ru-petr1708), widely used from the orthographic
reform of 1708 until the reform of 1917-1918: with the letters i, yat,
fita and izhitsa and the final hard sign.

%prep
%setup

%build

%install
install -d %buildroot%myspelldir
install -m644 ru_petr1708/ru_petr1708.aff ru_petr1708/ru_petr1708.dic %buildroot%myspelldir/

%files
%doc LICENSE README.md
%myspelldir/ru_petr1708.aff
%myspelldir/ru_petr1708.dic

%changelog
* Sun Dec 20 2026 Vitaly Lipatov <lav@altlinux.ru> 3.1-alt1
- initial build for ALT Sisyphus (git snapshot d4bfc7f, 2025-04-12)


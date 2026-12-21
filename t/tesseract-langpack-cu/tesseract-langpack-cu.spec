%define tess tesseract

Name: tesseract-langpack-cu
Version: 1.0
Release: alt1

Summary: Church Slavonic language data for Tesseract
Summary(ru_RU.UTF-8): Церковнославянские языковые файлы для Tesseract

License: MIT
Group: Graphics
Url: https://github.com/slavonic/church-slavonic-ocr

# Source-url: https://github.com/slavonic/church-slavonic-ocr/releases/download/v%version/cu.traineddata
Source: cu.traineddata
# Source1-url: https://raw.githubusercontent.com/slavonic/church-slavonic-ocr/v%version/model/MODEL_CARD.md
Source1: MODEL_CARD.md
# Source2-url: https://raw.githubusercontent.com/slavonic/church-slavonic-ocr/v%version/LICENSE
Source2: LICENSE

BuildArch: noarch

Requires: %tess >= 4.1.0

%description
Tesseract LSTM model for OCR of printed Church Slavonic liturgical texts
(Cyrillic with titla, superscript letters, accents and breathing marks,
letter-numerals). Use it with "tesseract -l cu".

%description -l ru_RU.UTF-8
Обученная LSTM-модель для распознавания печатных церковнославянских
богослужебных текстов движком Tesseract (кириллица с титлами, выносными
буквами, ударениями и придыханиями, буквенными числами).
Используется как "tesseract -l cu".

%prep
%setup -c -T
cp %SOURCE1 %SOURCE2 .

%install
install -D -m644 %SOURCE0 %buildroot%_datadir/%tess/tessdata/cu.traineddata

%files
%doc MODEL_CARD.md LICENSE
%_datadir/%tess/tessdata/cu.traineddata

%changelog
* Sun Dec 20 2026 Vitaly Lipatov <lav@altlinux.ru> 1.0-alt1
- initial build for ALT Sisyphus


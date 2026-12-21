%define tess tesseract
%define commit 6681f32d6775b5db3c9d297d50fa1a6f77ef542d

Name: tesseract-langpack-ru-petr1708
Version: 0.0.20260808
Release: alt1

Summary: Russian pre-reform orthography (1708-1918) language data for Tesseract
Summary(ru_RU.UTF-8): Языковые файлы Tesseract для русской дореформенной орфографии (1708-1918)

License: Apache-2.0
Group: Graphics
Url: https://github.com/slavenica/ru-petr1708-OCR

# Source-url: https://raw.githubusercontent.com/slavenica/ru-petr1708-OCR/%commit/models/ru-petr1708.traineddata
Source: ru-petr1708.traineddata
# Source1-url: https://raw.githubusercontent.com/slavenica/ru-petr1708-OCR/%commit/README.md
Source1: README.md
# Source2-url: https://raw.githubusercontent.com/slavenica/ru-petr1708-OCR/%commit/README.en.md
Source2: README.en.md
# Source3-url: https://raw.githubusercontent.com/slavenica/ru-petr1708-OCR/%commit/LICENSE
Source3: LICENSE
# Source4-url: https://raw.githubusercontent.com/slavenica/ru-petr1708-OCR/%commit/NOTICE
Source4: NOTICE

BuildArch: noarch

Requires: %tess >= 4.1.0

%description
Tesseract LSTM model for Russian books printed between the Petrine civil
type reform of 1708 and the orthographic reform of 1918. It recognizes
pre-reform letters including fita and izhitsa and includes a word
dictionary built from the ru_petr1708 Hunspell word list.
Use it with "tesseract -l ru-petr1708".

%description -l ru_RU.UTF-8
Обученная LSTM-модель Tesseract для русских книг, напечатанных между
петровской реформой гражданского шрифта 1708 года и орфографической
реформой 1918 года. Распознаёт дореформенные буквы, включая фиту и ижицу,
и содержит словарь на основе списка слов Hunspell ru_petr1708.
Используется как "tesseract -l ru-petr1708".

%prep
%setup -c -T
cp %SOURCE1 %SOURCE2 %SOURCE3 %SOURCE4 .

%install
install -D -m644 %SOURCE0 %buildroot%_datadir/%tess/tessdata/ru-petr1708.traineddata

%files
%doc README.md README.en.md LICENSE NOTICE
%_datadir/%tess/tessdata/ru-petr1708.traineddata

%changelog
* Sun Dec 20 2026 Vitaly Lipatov <lav@altlinux.ru> 0.0.20260808-alt1
- initial build for ALT Sisyphus (git snapshot 6681f32)


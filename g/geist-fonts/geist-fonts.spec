%define _unpackaged_files_terminate_build 1

Name: geist-fonts
Version: 1.10.0
Release: alt1

Summary: Geist is a font family created by Vercel
License: OFL-1.1
Group: System/Fonts/True type
Url: https://vercel.com/font
Vcs: https://github.com/vercel/geist-font

BuildArch: noarch

Source: %name-%version.tar

Requires(pre): fontconfig
BuildRequires(pre): rpm-build-fonts

%description
Geist is a font family created by Vercel. Geist Sans and Geist Mono were created
in collaboration with Basement Studio. Geist Pixel was created in collaboration
with Andres Briganti. Geist Serif was created by Evil Rabbit in collaboration
with Andres Briganti and Mark Davis.

%package -n fonts-ttf-geist-sans
Summary: Geist Sans font
Group: System/Fonts/True type
%description -n fonts-ttf-geist-sans
Geist Sans is a sans-serif typeface designed for legibility and simplicity.
It is a modern, geometric typeface that is based on the principles of classic
Swiss typography. It is designed to be used in headlines, logos, posters, and
other large display sizes.

%package -n fonts-ttf-geist-mono
Summary: Geist Mono font
Group: System/Fonts/True type
%description -n fonts-ttf-geist-mono
Geist Mono is a monospaced typeface that has been crafted to be the perfect
partner to Geist Sans. It is designed to be used in code editors, diagrams,
terminals, and other textbased interfaces where code is represented.

%package -n fonts-ttf-geist-pixel
Summary: Geist Pixel font
Group: System/Fonts/True type
%description -n fonts-ttf-geist-pixel
Geist Pixel is a pixel typeface designed to complement the Geist font family,
built on the same principles of minimalism, precision, and simplicity that
define the universe. Conceived as a display font, it pays homage to the pixel
font genre while expressing the brand's future-forward, visionary spirit, and
is available in five stylistic variants for a wide range of applications.

%package -n fonts-ttf-geist-serif
Summary: Geist Serif font
Group: System/Fonts/True type
%description -n fonts-ttf-geist-serif
Geist Serif is a high-contrast display serif with fine, saw-toothed serifs and
sharp hairlines. Its Regular and Square variants are suited to primary
typography, while Triangle and Heart offer more decorative alternatives.

%prep
%setup

%install
cd fonts/Geist/ttf
%ttf_fonts_install geist-sans
cd ../../GeistMono/ttf
%ttf_fonts_install geist-mono
cd ../../GeistPixel/ttf
%ttf_fonts_install geist-pixel
cd ../../GeistSerif/ttf
%ttf_fonts_install geist-serif

%files -n fonts-ttf-geist-sans -f fonts/Geist/ttf/geist-sans.files
%files -n fonts-ttf-geist-mono -f fonts/GeistMono/ttf/geist-mono.files
%files -n fonts-ttf-geist-pixel -f fonts/GeistPixel/ttf/geist-pixel.files
%files -n fonts-ttf-geist-serif -f fonts/GeistSerif/ttf/geist-serif.files

%changelog
* Tue Dec 29 2026 Anton Zhukharev <ancieg@altlinux.org> 1.10.0-alt1
- Packaged for ALT Sisyphus.

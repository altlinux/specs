Name: jetbrains-grazie-hunspell-en
Version: 0.9.12
Release: alt1

Summary: English Hunspell dictionary data for JetBrains Grazie
License: MIT and BSD-3-Clause and WordNet
Group: Development/Java
URL: https://plugins.jetbrains.com/plugin/12175-grazie
Source: %name-%version.tar
BuildArch: noarch

BuildRequires: java-21-openjdk-devel
BuildRequires: javapackages-local
BuildRequires: mvn(org.jetbrains.kotlin:kotlin-stdlib)

%description
English dictionary, trigram and spelling rule data for JetBrains Grazie.

%prep
%setup

%build
jar --create --no-manifest --file %name.jar -C resources .

%install
%mvn_artifact pom.xml %name.jar
%mvn_install

%files -f .mfiles
%doc resources/license

%changelog
* Fri Nov 27 2026 Ivan Khanas <xeno@altlinux.org> 0.9.12-alt1
- Initial build for Sisyphus.

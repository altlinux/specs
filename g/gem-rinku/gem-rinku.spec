%define        _unpackaged_files_terminate_build 1
%def_enable    check
%def_enable    doc
%def_enable    devel
%define        gemname rinku

Name:          gem-rinku
Version:       2.0.6
Release:       alt1
Summary:       Mostly autolinking
License:       ISC
Group:         Development/Ruby
Url:           https://github.com/vmg/rinku
Vcs:           https://github.com/vmg/rinku.git
Packager:      Vitaly Lipatov <lav@altlinux.ru>

Source:        %name-%version.tar
BuildRequires(pre): rpm-build-ruby
%if_enabled check
BuildRequires: gem(minitest)
%endif

%description
A fast and very smart autolinking library that acts as a drop-in
replacement for Rails auto_link.

%package doc
Summary:       Mostly autolinking documentation files
Group:         Development/Documentation
BuildArch:     noarch
Requires:      %name = %EVR

%description doc
Mostly autolinking documentation files.

%package devel
Summary:       Mostly autolinking development package
Group:         Development/Ruby
BuildArch:     noarch
Requires:      %name = %EVR

%description devel
Mostly autolinking development package.

%prep
%setup
# the test runs without bundler
sed -i "/^require 'bundler\/setup'/d" test/autolink_test.rb

%build
%ruby_build

%install
%ruby_install

%check
ruby -Ilib:ext/rinku test/autolink_test.rb

%files
%doc README.markdown COPYING
%ruby_gemspec
%ruby_gemlibdir
%ruby_gemextdir

%if_enabled doc
%files doc
%doc README.markdown
%ruby_gemdocdir
%endif

%if_enabled devel
%files devel
%doc README.markdown
%ruby_includedir/*
%endif

%changelog
* Thu Dec 03 2026 Vitaly Lipatov <lav@altlinux.ru> 2.0.6-alt1
- initial build for ALT Sisyphus

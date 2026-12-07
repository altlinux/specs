%define        _unpackaged_files_terminate_build 1
%def_enable    check
%def_enable    doc
%define        gemname fast_blank

Name:          gem-fast-blank
Version:       1.0.1
Release:       alt1
Summary:       Fast String blank? implementation
License:       MIT
Group:         Development/Ruby
Url:           https://github.com/SamSaffron/fast_blank
Vcs:           https://github.com/SamSaffron/fast_blank.git
Packager:      Vitaly Lipatov <lav@altlinux.ru>

Source:        %name-%version.tar
BuildRequires(pre): rpm-build-ruby
%if_enabled check
BuildRequires: gem(rspec)
%endif

%description
Provides a C-optimized String#blank? method for determining if a string is
blank, a faster replacement for the ActiveSupport implementation.

%package doc
Summary:       Fast String blank? implementation documentation files
Group:         Development/Documentation
BuildArch:     noarch
Requires:      %name = %EVR

%description doc
Fast String blank? implementation documentation files.

%prep
%setup
# guard watches files for the upstream author only and is not packaged in ALT
sed -i "/^gem 'guard-rspec'/d" Gemfile

%build
%ruby_build

%install
%ruby_install

%check
ruby -Ilib -Iext/fast_blank -rrspec/core -e 'exit RSpec::Core::Runner.run(["spec"])'

%files
%doc README.md MIT-LICENSE
%ruby_gemspec
%ruby_gemlibdir
%ruby_gemextdir

%if_enabled doc
%files doc
%doc README.md
%ruby_gemdocdir
%endif

%changelog
* Thu Dec 03 2026 Vitaly Lipatov <lav@altlinux.ru> 1.0.1-alt1
- initial build for ALT Sisyphus

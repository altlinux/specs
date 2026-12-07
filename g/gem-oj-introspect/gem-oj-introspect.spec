%define        _unpackaged_files_terminate_build 1
%def_enable    check
%def_enable    doc
%define        gemname oj-introspect

Name:          gem-oj-introspect
Version:       0.9.0
Release:       alt1
Summary:       Oj introspect parser
License:       MIT
Group:         Development/Ruby
Url:           https://gitlab.com/gitlab-org/ruby/gems/oj-introspect
Vcs:           https://gitlab.com/gitlab-org/ruby/gems/oj-introspect.git
Packager:      Vitaly Lipatov <lav@altlinux.ru>

Source:        %name-%version.tar
BuildRequires(pre): rpm-build-ruby
BuildRequires: gem-oj-devel
BuildRequires: gem(oj) >= 3.16.16
%if_enabled check
BuildRequires: gem(rspec)
%endif

%description
An Oj parser that embeds the start and end byte offsets of JSON objects
into the generated Ruby hashes.

%package doc
Summary:       Oj introspect parser documentation files
Group:         Development/Documentation
BuildArch:     noarch
Requires:      %name = %EVR

%description doc
Oj introspect parser documentation files.

%prep
%setup
# the gemspec packs every file of the tree, the packaging directory too
rm -rv .gear
# build with the internal headers of the system oj (gem-oj-devel)
sed -i "s|^OJ_HEADERS = .*|OJ_HEADERS = File.join(RbConfig::CONFIG['includedir'], 'oj')|" ext/oj-introspect/extconf.rb
grep -q "^OJ_HEADERS = File.join(RbConfig::CONFIG\['includedir'\], 'oj')" ext/oj-introspect/extconf.rb
# the specs run without bundler
sed -i '/^require "bundler\/setup"/d' spec/spec_helper.rb

%build
%ruby_build

%install
%ruby_install
# developer scripts of the upstream repository (bundler, console)
rm -v %buildroot%ruby_gemlibdir/bin/{setup,console,test_run}

%check
ruby -I%buildroot%ruby_gemextdir -Ilib -rrspec/core -e 'exit RSpec::Core::Runner.run(["spec"])'

%files
%doc README.md LICENSE.txt
%ruby_gemspec
%ruby_gemlibdir
%ruby_gemextdir

%if_enabled doc
%files doc
%doc README.md
%ruby_gemdocdir
%endif

%changelog
* Thu Dec 03 2026 Vitaly Lipatov <lav@altlinux.ru> 0.9.0-alt1
- initial build for ALT Sisyphus

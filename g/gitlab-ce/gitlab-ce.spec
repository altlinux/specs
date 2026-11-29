%define gitlab_dir %_datadir/gitlab
%define gitlab_libexecdir %_libexecdir/gitlab
%define gitlab_libdir %_libdir/gitlab
%define gitlab_confdir %_sysconfdir/gitlab
%define gitlab_statedir %_localstatedir/gitlab
%define gitlab_logdir %_logdir/gitlab
%define gitlab_node_modules %_datadir/gitlab-node-modules

# GITLAB_SHELL_VERSION (checked in %%build)
%define gitlab_shell_version 14.42.0
# MINIMUM_POSTGRES_VERSION of lib/gitlab/database.rb (checked in %%build)
%define pg_min_version 16
# the required upgrade stops of config/upgrade_path.yml (checked in %%build)
%define upgrade_stops 8.11 8.12 8.17 9.5 10.0 10.8 11.0 11.11 12.0 12.1 12.10 13.0 13.1 13.8 13.12 14.0 14.3 14.9 14.10 15.0 15.4 15.11 16.3 16.7 16.11 17.1 17.3 17.5 17.8 17.11 18.2 18.5 18.8 18.11
# the gem groups not needed to run GitLab (the same as .gear/predownloaded-bundler-without)
%define bundle_without development test coverage omnibus

Name: gitlab-ce
Version: 18.0.6
Release: alt1

Summary: GitLab Community Edition - self-hosted Git management platform

# GitLab FOSS is MIT; the installed vendor/bundle gemspecs supply the gem licenses.
# LGPL-2.1-or-later: gpgme, rchardet and timfel-krb5-auth (the latter two
# say LGPL in the gemspec; their source headers specify 2.1 or later).
# LGPL-3.0-only: device_detector; MPL-2.0: domain_name data and llhttp-ffi;
# WTFPL: reverse_markdown. domain_name also contains BSD-2/3-Clause code.
# Select MIT for diff-lcs (Artistic-2.0/GPL alternatives), sixarm_ruby_unaccent
# (Apache/Artistic/BSD/GPL/MPL alternatives) and other MIT dual-licensed gems.
# Select Ruby for prawn, ttfunk and pdf-core (Nonstandard in their gemspecs,
# Matz's terms in LICENSE, GPL alternatives in COPYING), and for icalendar.
# Select BSD-2-Clause for the Ruby/BSD gems and the nio4r event-loop code.
License: MIT AND Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND ISC AND Ruby AND LGPL-2.1-or-later AND LGPL-3.0-only AND MPL-2.0 AND WTFPL
Group: Development/Tools
Url: https://gitlab.com/gitlab-org/gitlab-foss

# Source-url: https://gitlab.com/gitlab-org/gitlab-foss/-/archive/v%version/gitlab-foss-v%version.tar.gz
Source: %name-%version.tar
# ruby gems (vendor/cache) and the sources of the gem extensions (vendor/cargo, vendor/go)
Source1: %name-production-%version.tar

Source2: gitlab.target
Source3: gitlab-migrate.service
Source4: gitlab-puma.service
Source5: gitlab-sidekiq.service
Source6: gitlab-mailroom.service
Source7: gitlab.sysusers
Source8: gitlab.tmpfiles
Source9: gitlab.logrotate
Source10: gitlab.sysconfig
Source11: gitlab-migrate
Source12: gitlab-db-env
Source13: gitlab-setup-secrets
Source14: gitlab-rake
Source15: gitlab-rails
Source16: gitlab.yml.sed
Source17: puma.rb.sed
Source18: gitlab.local.yml
Source19: database.yml
Source20: resque.yml
Source21: cable.yml
Source22: gitlab-nginx.conf
Source23: gitlab-upgrade-check
Source24: gitlab-ce-secrets.conf
Source25: gitlab-setup
Source26: README.ALT.md
Source27: README.ALT.ru.md

# WEBPACK_WORKERS: the number of the babel and terser workers (memory use of webpack)
Patch1: %name-webpack-workers.patch
# deep merge of config/gitlab.local.yml over config/gitlab.yml
Patch2: %name-local-settings.patch
# Gemfile.lock: gpgme 2.0.26 (gpgme 2 API) and rbtrace 0.5.2 (C23) build with
# the system; .gear/predownloaded-preinstall-hook applies it before the vendoring
Patch3: %name-gems-update.patch
# optional translations: offer only installed languages and retain English
Patch4: %name-installed-locales.patch
# Web IDE requires wasm excluded from ALT node modules; keep single-file editing
Patch5: %name-no-webide.patch
# check systemd units in the ALT package installation paths
Patch6: %name-packaged-units.patch
# use OpenSSH AuthorizedKeysCommand instead of generated authorized_keys
Patch7: %name-authorized-keys-command.patch
# initialize an existing empty database without DROP/CREATE or CREATEDB
Patch8: %name-existing-database-setup.patch

ExclusiveArch: x86_64

BuildRequires: ruby ruby-stdlibs libruby-devel
BuildRequires: gcc-c++ make rpm-build-cmake
# grpc links libstdc++ statically into its extension
BuildRequires: libstdc++-devel-static
BuildRequires: rust rust-cargo clang-devel
BuildRequires: golang
BuildRequires: node yarn
BuildRequires: gitlab-node-modules = %version
# the system libraries of the gem extensions
BuildRequires: libpq-devel libxml2-devel libxslt-devel libicu-devel libre2-devel
BuildRequires: gpgme2-devel libmagic-devel libkrb5-devel libyaml-devel libssl-devel
BuildRequires: libffi-devel zlib-devel

# the gems are vendored into the application: they provide nothing to the system
%add_findprov_skiplist %gitlab_dir/*
%add_findprov_skiplist %gitlab_libdir/*
# The library dependencies come from the extensions/ copies of the gem
# extensions; the scripts, templates and tools inside the gems are not run
# by GitLab (reStructuredText rendering of gitlab-markup needs
# python3-module-docutils, optional).
%add_findreq_skiplist %gitlab_libdir/bundle/ruby/*/gems/*
%add_findreq_skiplist %gitlab_libdir/bundle/ruby/*/bin/*
# the application is ruby (Requires below), its scripts, examples, templates
# and the built assets bring no dependencies
%add_findreq_skiplist %gitlab_dir/*

# The components of GitLab have to be of the same version (the upgrade requirements).
# The new helper and upgrade_path must be unpacked before the main %%pre.
Requires(pre): %name-upgrade-check = %version-%release
Requires: %name-assets = %EVR
Conflicts: %name-locales < %EVR
Conflicts: %name-locales > %EVR
Requires: gitaly = %version
Requires: gitlab-workhorse = %version
Requires: gitlab-pages = %version
Requires: gitlab-shell = %gitlab_shell_version
# the database may be on another host: only the client tools are required
# (the upgrade check, the dump before the migrations and gitlab-rake gitlab:db:*)
Requires: /usr/bin/psql /usr/bin/pg_dump
Requires: /usr/bin/ruby /usr/bin/bundle /usr/bin/git
# tzinfo reads the zone data of the system (/usr/share/zoneinfo)
Requires: tzdata

%description
GitLab Community Edition is a self-hosted Git repository management
platform with code reviews, issue tracking, CI/CD, activity feeds
and wikis.

The package contains the Rails application of GitLab FOSS with
the vendored gems and the frontend assets built from the sources.
The database is migrated by gitlab-migrate.service on the start of
gitlab.target; the upgrade of the package refuses to skip a required
upgrade stop of GitLab.

%package assets
Summary: Compiled frontend assets for GitLab Community Edition
Group: Development/Tools
BuildArch: noarch
# no Requires on gitlab-ce: it is x86_64 only (ExclusiveArch), the noarch
# subpackage would be unmet on the other architectures; gitlab-ce requires it

%description assets
The compiled frontend assets, including precompressed files for nginx
with gzip_static. Required by the version-matched Rails application.

%package locales
Summary: Optional translations for GitLab Community Edition
Group: Development/Tools
BuildArch: noarch
# no Requires on gitlab-ce (x86_64 only, see assets); gitlab-ce keeps the
# translations at its own version with Conflicts

%description locales
Non-English Gettext catalogs and compiled frontend translations for
GitLab Community Edition. Without this package GitLab runs in English.
Restart GitLab after installing or removing translations.

%package upgrade-check
Summary: Pre-installation upgrade checks for GitLab Community Edition
Group: Development/Tools
BuildArch: noarch

%description upgrade-check
The version-matched upgrade checker and upstream upgrade path are installed
before gitlab-ce runs its pre-installation script. This package does not
require the Rails application or the git account.

%prep
%setup -a1
%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch4 -p1
%patch5 -p1
%patch6 -p1
%patch7 -p1
%patch8 -p1

%build
# the hardcoded data of the spec have to match the sources
[ "$(cat GITLAB_SHELL_VERSION)" = "%gitlab_shell_version" ]
[ "$(cat GITALY_SERVER_VERSION)" = "%version" ]
[ "$(cat VERSION)" = "%version" ]
grep -q "^    MINIMUM_POSTGRES_VERSION = %pg_min_version$" lib/gitlab/database.rb
[ "$(ruby -ryaml -e 'puts YAML.load_file("config/upgrade_path.yml").map { |e| "#{e["major"]}.#{e["minor"]}" }.join(" ")')" = "%upgrade_stops" ]

# the gems with the extensions from the vendored sources, no network
export BUNDLE_VERSION=system
bundle config set --local deployment true
bundle config set --local path vendor/bundle
bundle config set --local without '%bundle_without'
bundle config set --local force_ruby_platform true
# the bundler of the system is older than the one of Gemfile.lock
bundle config set --local version system
bundle config set --local build.nokogiri --use-system-libraries
# pg: libpq by pkg-config, no RPATH to the system libdir of pg_config
bundle config set --local build.pg --with-pg-config=ignore
bundle config set --local build.re2 --enable-system-libraries
bundle config set --local build.ruby-magic --use-system-libraries
# gpgme 2.0.26 (Patch3) builds with gpgme 2 of the system
bundle config set --local build.gpgme --use-system-libraries
# grpc: the system OpenSSL instead of the bundled BoringSSL (it does not build
# with GCC 16: _Generic in C++), the C extension has pointer type warnings
bundle config set --local build.grpc "--with-ldflags='-Wl,--no-as-needed -lssl -lcrypto' --with-cflags='$(ruby -e 'print RbConfig::CONFIG["CFLAGS"]') -Wno-error=incompatible-pointer-types'"
mkdir -p .cargo-home
cat > .cargo-home/config.toml <<EOF
[source.crates-io]
replace-with = "vendored-sources"
[source.vendored-sources]
directory = "$PWD/vendor/cargo"
EOF
export CARGO_HOME=$PWD/.cargo-home CARGO_NET_OFFLINE=true
MAKEFLAGS="EMBED_OPENSSL=false" GRPC_RUBY_BUILD_PROCS=%__nprocs CXXFLAGS="-Wno-error=return-type" \
	bundle install --local --jobs=%__nprocs

# devfile: the prebuilt binary is removed from the gem, build it from the vendored modules
G=$(echo vendor/bundle/ruby/*/gems/devfile-*)
cp -a vendor/go/${G##*/}/. $G/
(cd $G/ext && GOFLAGS="-mod=vendor -buildvcs=false" GOTOOLCHAIN=local GOCACHE=$PWD/.gocache \
	go build -trimpath -ldflags=-s -o ../bin/devfile . && rm -r .gocache)

# the frontend: node_modules of the same GitLab version from gitlab-node-modules
cmp package.json %gitlab_node_modules/package.json
cmp yarn.lock %gitlab_node_modules/yarn.lock
ln -s %gitlab_node_modules/node_modules node_modules

# Gitlab.revision runs git without REVISION (the sources are not a git checkout)
[ -s REVISION ] || echo v%version > REVISION

# the settings of the package and stubs of the local ones to boot Rails without services
sed -f %SOURCE16 config/gitlab.yml.example > config/gitlab.yml
# every rule of gitlab.yml.sed has to match
[ "$(grep -c '^    secret_file: /etc/' config/gitlab.yml)" = 4 ]
grep -q 'gitaly_address: unix:/var/lib/gitlab/tmp/sockets/private/gitaly.socket' config/gitlab.yml
grep -q '^    path: "/var/lib/gitlab/backups"' config/gitlab.yml
grep -q '^    path: /usr/libexec/gitlab-shell/$' config/gitlab.yml
sed -f %SOURCE17 config/puma.rb.example > config/puma.rb
cp %SOURCE19 config/database.yml
cp config/resque.yml.example config/resque.yml
# the secrets Rails creates on the boot go to the build dir (GITLAB_LOCAL_CONFIG of Patch2)
mkdir -p tmp/build
cat > tmp/build/gitlab.local.yml <<EOF
production:
  gitlab_shell:
    secret_file: $PWD/tmp/build/gitlab_shell_secret
  workhorse:
    secret_file: $PWD/tmp/build/gitlab_workhorse_secret
  pages:
    secret_file: $PWD/tmp/build/gitlab_pages_secret
  gitlab_kas:
    secret_file: $PWD/tmp/build/gitlab_kas_secret
EOF
export GITLAB_LOCAL_CONFIG=$PWD/tmp/build/gitlab.local.yml

# tailwind, gettext:compile, Sprockets (terser through ExecJS with node) and webpack
# as omnibus-gitlab does
export RAILS_ENV=production NODE_ENV=production USE_DB=false SKIP_STORAGE_VALIDATION=true
export NO_SOURCEMAPS=true NODE_OPTIONS=--max-old-space-size=5120 WEBPACK_WORKERS=2
bundle exec rake gitlab:assets:compile
test -s public/assets/webpack/manifest.json

%install
mkdir -p %buildroot%gitlab_dir
cp -a . %buildroot%gitlab_dir/
cd %buildroot%gitlab_dir

# the build files, the sources of the compiled assets (as omnibus-gitlab does)
# and what is not used to run GitLab
rm -v node_modules
rm -r .cargo-home vendor/cache vendor/cargo vendor/go tmp log builds shared app/assets vendor/assets
rm -v config/database.yml config/resque.yml config/secrets.yml
find . -maxdepth 1 -name '.[!.]*' ! -name .bundle -exec rm -rv {} +
rm -v babel.config.js eslint.config.mjs postcss.config.js
# the development and CI scripts (scripts/frontend is used by the assets build only)
# and the patches of node_modules (applied in gitlab-node-modules)
rm -r scripts patches
# The POT template is used only for extracting/linting translations.
rm -v locale/gitlab.pot
chmod a-x Rakefile vendor/gems/*/Rakefile
# the tests, the build files and the extension sources of the gems: the built
# extensions are in extensions/ and in lib/ of the gems (ext/ for the ffi ones)
B=$(echo vendor/bundle/ruby/*)
rm -r $B/cache
for d in $B/gems/* ; do
	for i in spec test tests .github ; do
		[ ! -e "$d/$i" ] || rm -r "$d/$i"
	done
	# ext/: only the built extensions (the ffi ones load them from there)
	[ ! -d "$d/ext" ] || find "$d/ext" -type f ! -name '*.so' ! -name '*.rb' -delete
done
find $B/gems \( -name '*.[ch]' -o -name '*.cc' -o -name '*.cpp' -o -name '*.hh' -o -name '*.hpp' -o -name '*.o' -o -name '*.a' \
	-o -name Makefile -o -name mkmf.log -o -name 'CMakeLists.txt' \) -type f -delete
find $B -name gem_make.out -type f -delete
# grpc: the sources of the C core, the extension is in src/ruby/lib
G=$(echo $B/gems/grpc-[0-9]*)
rm -r $G/include $G/src/core $G/src/ruby/ext $G/third_party
# rugged: the bundled libgit2 is linked statically
rm -r $B/gems/rugged-[0-9]*/vendor
# devfile: the Go sources of the binary
rm -r $B/gems/devfile-[0-9]*/ext
find $B -depth -type d -empty -delete
# the gems have the compiled extensions: they go to the arch dependent dir
mkdir -p %buildroot%gitlab_libdir
mv vendor/bundle %buildroot%gitlab_libdir/bundle
ln -s %gitlab_libdir/bundle vendor/bundle

# the state and the logs of the application
ln -s %gitlab_statedir/tmp tmp
ln -s %gitlab_logdir log
ln -s %gitlab_statedir/builds builds
ln -s %gitlab_statedir/shared shared
[ ! -e public/uploads ] || rm -r public/uploads
ln -s %gitlab_statedir/uploads public/uploads

# the local settings
for i in gitlab.local.yml database.yml resque.yml cable.yml secrets.yml ; do
	ln -s %gitlab_confdir/$i config/$i
done
cd -

# Split whole language directories, including generated/digested JS and .gz.
# Keep English (including en_GB) and the locale roots in the main/assets RPMs.
: > %name-locales.files
: > %name-main-excludes.files
: > %name-assets-excludes.files
for tree in locale public/assets/locale ; do
	for dir in %buildroot%gitlab_dir/$tree/*/ ; do
		[ -d "$dir" ] || continue
		lang=${dir%/}
		case ${lang##*/} in en|en_*) continue ;; esac
		path=${dir#%buildroot}
		printf '%s\n' "$path" >> %name-locales.files
		if [ "$tree" = locale ]; then
			printf '%%%%exclude %s\n' "$path" >> %name-main-excludes.files
		else
			printf '%%%%exclude %s\n' "$path" >> %name-assets-excludes.files
		fi
	done
done

install -Dpm640 %SOURCE18 %buildroot%gitlab_confdir/gitlab.local.yml
install -Dpm640 %SOURCE19 %buildroot%gitlab_confdir/database.yml
install -Dpm640 %SOURCE20 %buildroot%gitlab_confdir/resque.yml
install -Dpm640 %SOURCE21 %buildroot%gitlab_confdir/cable.yml
for i in secrets.yml .gitlab_workhorse_secret .gitlab_pages_secret .gitlab_kas_secret ; do
	touch %buildroot%gitlab_confdir/$i
done
install -Dpm644 %SOURCE10 %buildroot%_sysconfdir/sysconfig/gitlab

install -Dpm644 %SOURCE2 %buildroot%_unitdir/gitlab.target
install -Dpm644 lib/support/systemd/gitlab.slice %buildroot%_unitdir/gitlab.slice
install -Dpm644 %SOURCE3 %buildroot%_unitdir/gitlab-migrate.service
install -Dpm644 %SOURCE4 %buildroot%_unitdir/gitlab-puma.service
install -Dpm644 %SOURCE5 %buildroot%_unitdir/gitlab-sidekiq.service
install -Dpm644 %SOURCE6 %buildroot%_unitdir/gitlab-mailroom.service
install -Dpm644 %SOURCE7 %buildroot%_sysusersdir/gitlab.conf
install -Dpm644 %SOURCE8 %buildroot%_tmpfilesdir/gitlab.conf
install -Dpm644 %SOURCE9 %buildroot%_logrotatedir/gitlab

install -Dpm755 %SOURCE11 %buildroot%gitlab_libexecdir/gitlab-migrate
install -Dpm755 %SOURCE12 %buildroot%gitlab_libexecdir/gitlab-db-env
install -Dpm755 %SOURCE13 %buildroot%gitlab_libexecdir/gitlab-setup-secrets
install -Dpm755 %SOURCE14 %buildroot%_bindir/gitlab-rake
install -Dpm755 %SOURCE15 %buildroot%_bindir/gitlab-rails
cp %SOURCE22 %SOURCE26 %SOURCE27 .
install -Dpm755 %SOURCE25 %buildroot%_bindir/gitlab-setup
install -Dpm755 %SOURCE23 %buildroot%gitlab_libexecdir/gitlab-upgrade-check
sed -i -e 's/@VERSION@/%version/g' -e 's/@PG_MIN_VERSION@/%pg_min_version/g' \
	%buildroot%gitlab_libexecdir/gitlab-upgrade-check
install -Dpm644 config/upgrade_path.yml %buildroot%_datadir/%name-upgrade-check/upgrade_path.yml
# These consumers are independently startable and do not require migrations.
# Keep the drop-ins in gitlab-ce: the components can be used without Rails.
for unit in gitaly gitlab-workhorse gitlab-pages ; do
	install -Dpm644 %SOURCE24 %buildroot%_unitdir/$unit.service.d/gitlab-ce-secrets.conf
done

mkdir -p %buildroot%gitlab_statedir/{tmp/{pids,sockets/private,cache},repositories,uploads,shared,builds,backups}
mkdir -p %buildroot%gitlab_logdir

%pre
%sysusers_create_package %name %SOURCE7
%gitlab_libexecdir/gitlab-upgrade-check "$1"

%post
%post_systemd_postponed gitlab.target

%preun
%preun_systemd gitlab.target gitlab-migrate.service gitlab-puma.service gitlab-sidekiq.service gitlab-mailroom.service

%files -f %name-main-excludes.files
%doc README.md LICENSE gitlab-nginx.conf README.ALT.md README.ALT.ru.md
%gitlab_dir/
%exclude %gitlab_dir/public/assets/
%gitlab_libdir/
%dir %gitlab_libexecdir
%gitlab_libexecdir/gitlab-migrate
%gitlab_libexecdir/gitlab-setup-secrets
%_bindir/gitlab-rake
%_bindir/gitlab-rails
%_bindir/gitlab-setup
%dir %attr(0750,root,git) %gitlab_confdir
%config(noreplace) %attr(0640,root,git) %gitlab_confdir/gitlab.local.yml
%config(noreplace) %attr(0640,root,git) %gitlab_confdir/database.yml
%config(noreplace) %attr(0640,root,git) %gitlab_confdir/resque.yml
%config(noreplace) %attr(0640,root,git) %gitlab_confdir/cable.yml
%ghost %config(noreplace,missingok) %attr(0640,root,git) %gitlab_confdir/secrets.yml
%ghost %config(noreplace,missingok) %attr(0640,root,git) %gitlab_confdir/.gitlab_workhorse_secret
%ghost %config(noreplace,missingok) %attr(0640,root,git) %gitlab_confdir/.gitlab_pages_secret
%ghost %config(noreplace,missingok) %attr(0640,root,git) %gitlab_confdir/.gitlab_kas_secret
%config(noreplace) %_sysconfdir/sysconfig/gitlab
%_unitdir/gitlab.target
%_unitdir/gitlab.slice
%_unitdir/gitlab-migrate.service
%_unitdir/gitlab-puma.service
%_unitdir/gitlab-sidekiq.service
%_unitdir/gitlab-mailroom.service
%_unitdir/gitaly.service.d/
%_unitdir/gitlab-workhorse.service.d/
%_unitdir/gitlab-pages.service.d/
%_sysusersdir/gitlab.conf
%_tmpfilesdir/gitlab.conf
%config(noreplace) %_logrotatedir/gitlab
%dir %attr(0750,git,git) %gitlab_statedir
%dir %attr(0750,git,git) %gitlab_statedir/tmp
%dir %attr(0750,git,git) %gitlab_statedir/tmp/pids
%dir %attr(0750,git,git) %gitlab_statedir/tmp/sockets
%dir %attr(0750,git,git) %gitlab_statedir/tmp/sockets/private
%dir %attr(0750,git,git) %gitlab_statedir/tmp/cache
%dir %attr(2770,git,git) %gitlab_statedir/repositories
%dir %attr(0700,git,git) %gitlab_statedir/uploads
%dir %attr(0750,git,git) %gitlab_statedir/shared
%dir %attr(0750,git,git) %gitlab_statedir/builds
%dir %attr(0700,git,git) %gitlab_statedir/backups
%dir %attr(0750,git,git) %gitlab_logdir

%files assets -f %name-assets-excludes.files
%gitlab_dir/public/assets/

%files locales -f %name-locales.files

%files upgrade-check
%dir %gitlab_libexecdir
%gitlab_libexecdir/gitlab-upgrade-check
%gitlab_libexecdir/gitlab-db-env
%_datadir/%name-upgrade-check/

%changelog
* Sun Nov 29 2026 Vitaly Lipatov <lav@altlinux.ru> 18.0.6-alt1
- initial build for ALT Sisyphus

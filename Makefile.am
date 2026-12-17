LANG1=shi
TARGETS_COMMON = \
	$(LANG1).automorf.hfst \
	$(LANG1).automorf.bin \
	$(LANG1).autogen.hfst \
	$(LANG1).autogen.bin \
	$(LANG1).rlx.bin

$(LANG1).automorf.hfst: $(LANG1).LR.hfst
	hfst-invert $< | hfst-fst2fst -O -o $@

$(LANG1).autogen.hfst: $(LANG1).RL.hfst
	hfst-fst2fst -O $< -o $@

$(LANG1).LR.hfst: .deps/$(LANG1).LR.lexd.hfst .deps/$(LANG1).twol.hfst
	hfst-compose-intersect -1 .deps/$(LANG1).LR.lexd.hfst -2 .deps/$(LANG1).twol.hfst -o $@

$(LANG1).RL.hfst: .deps/$(LANG1).RL.lexd.hfst .deps/$(LANG1).twol.hfst
	hfst-compose-intersect -1 .deps/$(LANG1).RL.lexd.hfst -2 .deps/$(LANG1).twol.hfst -o $@

.deps/$(LANG1).LR.lexd.hfst: apertium-$(LANG1).$(LANG1).lexd .deps/.d
	grep -v 'Dir/RL' $< > .deps/$(LANG1).LR.lexd
	lexd .deps/$(LANG1).LR.lexd .deps/$(LANG1).LR.lexd.att
	hfst-txt2fst .deps/$(LANG1).LR.lexd.att -o $@

.deps/$(LANG1).RL.lexd.hfst: apertium-$(LANG1).$(LANG1).lexd .deps/.d
	grep -v 'Dir/LR' $< > .deps/$(LANG1).RL.lexd
	lexd .deps/$(LANG1).RL.lexd .deps/$(LANG1).RL.lexd.att
	hfst-txt2fst .deps/$(LANG1).RL.lexd.att -o $@

.deps/$(LANG1).twol.hfst: apertium-$(LANG1).$(LANG1).twol .deps/.d
	hfst-twolc $< -o $@

$(LANG1).automorf.bin: $(LANG1).automorf.hfst
	hfst-fst2txt $< -o .deps/$(LANG1).automorf.att
	lt-comp lr .deps/$(LANG1).automorf.att $@

$(LANG1).autogen.bin: $(LANG1).autogen.hfst
	hfst-fst2txt $< -o .deps/$(LANG1).autogen.att
	lt-comp lr .deps/$(LANG1).autogen.att $@

$(LANG1).rlx.bin: apertium-$(LANG1).$(LANG1).rlx
	cg-comp $< $@

.deps/.d:
	mkdir -p .deps
	touch $@

all-local: $(TARGETS_COMMON)
	apertium-validate-modes modes.xml
	apertium-gen-modes modes.xml

CLEANFILES = $(TARGETS_COMMON)
clean-local:
	rm -rf .deps modes

EXTRA_DIST = \
	apertium-$(LANG1).$(LANG1).lexd \
	apertium-$(LANG1).$(LANG1).twol \
	apertium-$(LANG1).$(LANG1).rlx \
	modes.xml \
	dev/tags.tsv

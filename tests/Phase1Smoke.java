import java.nio.file.Path;

import org.nlogo.headless.HeadlessWorkspace;
import org.nlogo.plot.PlotPoint;

final class Phase1Smoke {
    public static void main(String[] args) throws Exception {
        if (args.length != 1) {
            throw new IllegalArgumentException("Expected one argument: the path to demo.nlogox");
        }
        String path = Path.of(args[0]).toAbsolutePath().toString();
        HeadlessWorkspace compiler = HeadlessWorkspace.newInstance();
        try {
            compiler.compilerTestingMode_$eq(true);
            compiler.open(path, false);
        } finally {
            compiler.dispose();
        }
        HeadlessWorkspace model = HeadlessWorkspace.newInstance();
        try {
            model.setShouldUpdatePlots(true);
            model.open(path, false);
            testLearningAndMaturity(model);
            testBounds(model);
            testLifecycle(model);
            testMeasurements(model);
        } finally {
            model.dispose();
        }
    }

    private static void testLearningAndMaturity(HeadlessWorkspace model) throws Exception {
        model.command("""
            clear-all
            create-nests 1 [
              set nest-type [0 1 1 0]
              set nest-occupation-time 80
              set nest-deterioration-time 5
            ]
            create-hosts 1 [
              create-nest-host-link-with nest 0
              host-learn-nest-type
            ]
            create-parasites 1 [
              create-nest-parasite-link-with nest 0
              parasite-learn-nest-type
            ]
            """);
        check(model, "[host-my-nest-occupation-time-belief] of host 1 = 80");
        check(model, "[host-my-nest-deterioration-time-belief] of host 1 = 5");
        check(model, "[parasite-my-nest-occupation-time-belief] of parasite 2 = 80");
        check(model, "[parasite-my-nest-deterioration-time-belief] of parasite 2 = 5");
        model.command("ask hosts [ host-abandon-old-nest host-create-nest ]");
        check(model, "[nest-occupation-time] of nest 3 = 80 and [nest-deterioration-time] of nest 3 = 5");
        model.command("""
            set rw-parasite-egg-type-switch false
            set rw-parasite-egg-incubation-time-switch false
            set rw-parasite-maturity-time-switch true
            set rw-parasite-reproduction-cycle-switch false
            set rw-parasite-step-size-switch false
            set rw-parasite-vision-radius-switch false
            set rw-parasite-vision-angle-switch false
            set var-mutation-chance 1
            ask hosts [ set host-maturity-time 47 ]
            ask parasites [ set parasite-maturity-time 0 parasite-egg-mutate ]
            """);
        check(model, "[parasite-maturity-time] of parasite 2 = 1");
        check(model, "[host-maturity-time] of host 1 = 47");
        System.out.println("Distinct learned timers, rebuilt nest timers, and parasite maturity mutation passed.");
    }

    private static void testBounds(HeadlessWorkspace model) throws Exception {
        model.command("""
            resize-world 0 7 0 7
            set init-var-num-nests 2
            set init-parasite-percentage 50
            set init-var-num-nest-features 3
            set init-var-num-egg-features 5
            set init-var-host-tolerance 1000
            set init-var-host-reproduction-cycle 1
            set init-var-egg-incubation-time 0
            set init-var-host-maturity-time 0
            set init-var-parasite-vision-radius 100
            set init-var-parasite-vision-angle 360
            set genesis-mode-switch true
            setup
            """);
        check(model, "var-host-reproduction-cycle = 2 and var-parasite-reproduction-cycle = 2");
        check(model, "var-egg-incubation-time = 1 and var-host-maturity-time = 1 and var-parasite-maturity-time = 1");
        check(model, "var-host-tolerance = 5 and var-parasite-tolerance = 3 and var-parasite-vision-radius = 8");
        check(model, "count eggs = 1 and count parasitic-eggs = 1");
        check(model, "all? eggs [egg-host-reproduction-cycle = 2 and egg-host-tolerance = 5]");
        check(model, "all? parasitic-eggs [egg-parasite-reproduction-cycle = 3 and egg-parasite-tolerance = 3]");
        model.command("set genesis-mode-switch false setup");
        check(model, "all? parasitic-eggs [egg-parasite-reproduction-cycle = 2]");
        model.command("clear-all");
        check(model, "nest-diversity = 0 and host-diversity = 0 and parasite-diversity = 0");
        model.command("""
            create-nests 1 [ set nest-type [0 0] ]
            create-hosts 1 [ set host-egg-type [0 0] ]
            create-parasites 1 [
              set parasite-egg-type [0 0]
              set parasite-my-nest-type-belief [0 1 0]
            ]
            """);
        check(model, "nest-diversity = 0 and host-diversity = 0 and parasite-diversity = 0");
        model.command("""
            set var-mutation-chance 1
            set rw-host-egg-type-switch false
            set rw-host-egg-incubation-time-switch true
            set rw-host-maturity-time-switch true
            set rw-host-reproduction-cycle-switch true
            set rw-parasite-egg-incubation-time-switch true
            set rw-parasite-reproduction-cycle-switch true
            set rw-parasite-step-size-switch true
            set rw-parasite-vision-radius-switch true
            set rw-parasite-vision-angle-switch true
            random-seed 42
            repeat 64 [
              ask hosts [
                set host-reproduction-cycle 2
                set host-egg-incubation-time 1
                set host-maturity-time 1
                set host-tolerance 2
                host-egg-mutate
                rw-host-tolerance
                if host-reproduction-cycle < 2 or host-egg-incubation-time < 1 or host-maturity-time < 1 or
                  host-tolerance < 0 or host-tolerance > 2 [ error "Host mutation out of bounds" ]
              ]
              ask parasites [
                set parasite-reproduction-cycle 2
                set parasite-egg-incubation-time 1
                set parasite-maturity-time 1
                set parasite-tolerance 3
                set parasite-step-size 0.5
                set parasite-vision-radius world-width
                set parasite-vision-angle 360
                parasite-egg-mutate
                rw-parasite-tolerance
                if parasite-reproduction-cycle < 2 or parasite-egg-incubation-time < 1 or parasite-maturity-time < 1
                  or parasite-tolerance < 0 or parasite-tolerance > 3 or parasite-step-size < 0
                  or parasite-vision-radius > world-width or parasite-vision-angle > 360 [ error "Parasite mutation out of bounds" ]
                set parasite-vision-radius 1
                set parasite-vision-angle 1
                parasite-egg-mutate
                if parasite-vision-radius < 1 or parasite-vision-angle < 1 [ error "Vision below its minimum" ]
              ]
            ]
            set rw-host-tolerance-switch false
            set rw-parasite-tolerance-switch false
            ask hosts [
              set host-timer 0
              set host-reproduction-cycle 0
              set host-parent? false
              host-act-mature
            ]
            ask parasites [
              set parasite-timer 0
              set parasite-reproduction-cycle 0
              set parasite-vision-angle 361
              parasite-act-mature
            ]
            """);
        check(model, "all? hosts [host-reproduction-cycle = 2]");
        check(model, "all? parasites [parasite-reproduction-cycle = 2 and parasite-vision-angle = 360]");
        model.command("""
            create-nests 1 [ set nest-type [1 1] ]
            create-hosts 1 [ set host-egg-type [1 1] ]
            create-parasites 1 [ set parasite-egg-type [1 1] ]
            """);
        check(model, "nest-diversity = 2 and host-diversity = 2 and parasite-diversity = 2");
        System.out.println("Initialization, mutation, legacy cycle/vision recovery, and 0/1/2-member diversity checks passed.");
    }

    private static void testLifecycle(HeadlessWorkspace model) throws Exception {
        model.command("""
            clear-all
            create-nests 1 [ set nest-state "destruction" ]
            create-hosts 1 [
              set host-state "learning"
              set host-learning-time 1
              create-nest-host-link-with nest 0
            ]
            create-parasites 1 [
              set parasite-state "learning"
              set parasite-learning-time 1
              set parasite-timer 1
              create-nest-parasite-link-with nest 0
            ]
            create-eggs 1 [ set egg-state "creation" create-nest-egg-link-with nest 0 ]
            create-parasitic-eggs 1 [ set egg-state "incubation" ]
            go-nests
            go-eggs
            go-hosts
            go-parasitic-eggs
            go-parasites
            """);
        check(model, "not any? turtles and not any? links");

        model.command("""
            clear-all
            create-nests 1
            create-hosts 1 [
              set host-parent? true
              set host-state "maturity"
              set host-maturity-time 10
              set host-reproduction-cycle 2
              set host-my-nest-type-belief [0 1]
              set host-my-nest-occupation-time-belief 80
              set host-my-nest-deterioration-time-belief 5
              set host-egg-type [0 0]
              set host-egg-incubation-time 2
              create-nest-host-link-with nest 0
            ]
            ask nests [ die ]
            go-hosts
            """);
        check(model, "count hosts = 1 and all? hosts [not host-parent?] and not any? eggs");
        model.command("go-hosts");
        check(model, "count nests = 1 and count eggs = 1 and count host-egg-links = 1");
        check(model, "all? hosts [host-parent? and host-my-egg-type-belief = [0 0]]");

        model.command("""
            clear-all
            create-nests 3 [ set nest-type [0 1] ]
            create-eggs 1 [
              set egg-type [0 1]
              set egg-state "incubation"
              set egg-timer 3
              set egg-incubation-time 3
              set egg-host-learning-time 4
              create-nest-egg-link-with nest 0
            ]
            create-eggs 1 [
              set egg-type [0 1]
              set egg-state "incubation"
              set egg-timer 5
              set egg-incubation-time 10
              create-nest-egg-link-with nest 1
            ]
            create-parasitic-eggs 1 [
              set egg-type [1 1]
              set egg-state "incubation"
              create-nest-egg-link-with nest 2
            ]
            create-hosts 1 [
              set host-state "maturity"
              set host-parent? true
              set host-maturity-time 10
              set host-reproduction-cycle 10
              set host-my-egg-type-belief [0 0]
              set host-tolerance 0
              create-nest-host-link-with nest 2
            ]
            create-parasites 1 [
              set parasite-my-nest-type-belief [0 1]
              set parasite-tolerance 0
              set parasite-egg-type [1 1]
              set parasite-egg-incubation-time 8
              set parasite-reproduction-cycle 2
              create-nest-parasite-links-with nests
            ]
            go-eggs
            go-hosts
            ask parasites [ parasite-lay-egg ]
            """);
        check(model, "count hosts = 2 and [egg-state] of egg 3 = \"destruction\"");
        check(model, "count parasitic-eggs = 2 and [egg-state] of parasitic-egg 5 = \"destruction\"");
        check(model, "[egg-timer] of parasitic-egg 4 = 0 and [egg-state] of parasitic-egg 4 = \"creation\"");
        check(model, "[egg-parasite-reproduction-cycle] of parasitic-egg 4 = 2 and count nest-egg-links = 3");
        model.command("""
            ask parasitic-egg 4 [ set egg-state "incubation" set egg-timer 5 ]
            ask parasites [ set parasite-egg-type [1 0] parasite-lay-egg ]
            """);
        check(model, "[egg-type] of parasitic-egg 4 = [1 0] and [egg-timer] of parasitic-egg 4 = 0");
        check(model, "not any? [nest-viable-eggs] of nest 0 and not any? [nest-viable-eggs] of nest 2");
        model.command("""
            ask parasitic-egg 4 [ set egg-state "destruction" ]
            ask parasites [ parasite-lay-egg ]
            """);
        check(model, "all? (turtle-set eggs parasitic-eggs) [egg-state = \"destruction\"]");
        System.out.println("Nest loss, orphaned eggs and juveniles, one hatch, rejection, and viable re-parasitism passed.");
    }

    private static void testMeasurements(HeadlessWorkspace model) throws Exception {
        model.command("""
            set init-var-num-nests 2
            set init-parasite-percentage 50
            set init-var-host-learning-time 1
            set init-var-egg-incubation-time 1
            set init-var-host-maturity-time 1
            set init-var-host-death-time 1
            set init-var-host-reproduction-cycle 2
            set genesis-mode-switch true
            set nest-diversity-switch true
            set host-diversity-switch true
            set parasite-diversity-switch true
            setup
            """);
        check(model, "ticks = 0 and not simulation-finished?");
        checkPoint(model, "# of nests", "default", 0, 0, 2);
        checkPoint(model, "# of eggs", "all", 0, 0, 1);
        checkPoint(model, "Host diversity", "default", 0, 0, 0);
        model.command("repeat 3 [ go ]");
        check(model, "ticks = 3 and count hosts = 1 and count parasites = 1");
        checkPoint(model, "Mean maturity time of hosts over time", "default", 0, 3, 1);
        checkPoint(model, "Host diversity", "default", 3, 3, 0);
        model.command("set init-var-num-nests (count patches + 1)");
        try {
            model.command("setup");
            throw new IllegalStateException("Setup did not reject more nests than patches");
        } catch (org.nlogo.api.LogoException expected) {
            if (!expected.getMessage().contains("one initial nest per patch")) {
                throw expected;
            }
        }
        check(model, "ticks = 3 and count nests = 2 and count hosts = 1 and count parasites = 1");
        model.command("repeat 30 [ go ]");
        check(model, "ticks = 9 and simulation-finished? and not any? hosts and not any? parasites");
        checkPoint(model, "# of hosts", "default", 9, 9, 0);
        checkPoint(model, "# of parasites", "default", 9, 9, 0);
        model.command("set init-var-num-nests 0 setup go");
        check(model, "ticks = 0 and simulation-finished?");
        System.out.println("Widget compilation, setup validation, true plot coordinates, and interactive stop timing passed.");
    }

    private static void checkPoint(HeadlessWorkspace model, String plot, String pen, int index, double x, double y) {
        PlotPoint point = model.plotManager().maybeGetPlot(plot).get().getPen(pen).get().points().apply(index);
        if (point.x() != x || point.y() != y) {
            throw new IllegalStateException("Unexpected point for " + plot + ": " + point);
        }
    }

    private static void check(HeadlessWorkspace model, String assertion) throws Exception {
        if (!Boolean.TRUE.equals(model.report(assertion))) {
            throw new IllegalStateException("Check failed: " + assertion);
        }
    }
}

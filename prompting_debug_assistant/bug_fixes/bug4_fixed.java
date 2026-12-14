// Calculate the fraction of a reading goal that is complete.
public class bug4_fixed {
    static double completionFraction(int pagesRead, int goal) {
        return (double) pagesRead / goal;
    }

    static int pagesRemaining(int pagesRead, int goal) {
        return goal - pagesRead;
    }

    public static void main(String[] args) {
        int pagesRead = 3;
        int goal = 4;
        int remaining = pagesRemaining(pagesRead, goal);
        String progress = pagesRead + " of " + goal;
        System.out.println("Pages read: " + progress);
        System.out.println("Pages remaining: " + remaining);
        double fraction = completionFraction(pagesRead, goal);
        System.out.println("Fraction complete: " + fraction);
    }
}

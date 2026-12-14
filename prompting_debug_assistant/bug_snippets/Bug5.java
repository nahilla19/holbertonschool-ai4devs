// Calculate the fraction of a reading goal that is complete.
public class Bug5 {
    static double completionFraction(int pagesRead, int goal) {
        return pagesRead / goal;
    }

    public static void main(String[] args) {
        int pagesRead = 3;
        int goal = 4;
        double fraction = completionFraction(pagesRead, goal);
        System.out.println("Fraction complete: " + fraction);
    }
}

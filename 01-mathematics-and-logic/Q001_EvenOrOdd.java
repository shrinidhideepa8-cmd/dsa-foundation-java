/*
 * Q001. Even or Odd  [Easy • CUSTOM]
 * Module: 01. Mathematics & Logic
 * Link:   none (custom problem: practise locally)
 *
 * Problem:
 *   Given an integer n, return whether it is even or odd.
 *
 * Status: TODO
 *   (change to DONE once you've solved it yourself, or REVISIT if you
 *    want to come back to it; your README updates when you push)
 *
 * Time Complexity:  O(?)
 * Space Complexity: O(?)
 *
 * Approach / notes:
 *
 */
import java.util.Scanner;

public class Q001_EvenOrOdd {

    static String evenOrOdd(int n) {
        return (n % 2 == 0) ? "Even" : "Odd";
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter a number: ");
        int n = sc.nextInt();
        System.out.println(evenOrOdd(n));
        sc.close();
    }
}

class Solution {
    public boolean isPalindrome(String s) {
        int l = 0;
        int r = s.length() - 1;
        // while l is less than r 
        while(l < r) {
        // move l forward until it point to an alphanumerica char
            while (l < r && !alphaNum(s.charAt(l))) {
                l++;
            }
        // move r backward until it point to an alphanumeric char
            while ( r > l && !alphaNum(s.charAt(r))) {
                r--;
            }
        // compare the lowecase char at l and r:
            // if they don't match 
            // return False
            if (Character.toLowerCase(s.charAt(l)) != Character.toLowerCase(s.charAt(r))) {
                return false;
            }
        // move both pointers inward l += 1 r -= 1
            l++;
            r--;
        }
        // if loop finishes without mismatches return true
        return true;
    }

    public boolean alphaNum(char c) {
        return (c >= 'A' && c <= 'Z' ||  c >= 'a' && c <= 'z' || c >= '0' && c<= '9');
    }
}

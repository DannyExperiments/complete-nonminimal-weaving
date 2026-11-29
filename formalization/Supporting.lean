import Std

namespace Weaving

/-- Multiplying the two power series after scaling each nth coefficient
by 4^n n! gives a binomial convolution. This recursion instead builds
the same scaled coefficients from the differential equation for the series:
s₀=1, s₁=3, sₖ₊₂=(4k+7)sₖ₊₁−4(k+1)sₖ. -/
def scaledPair : Nat → Int × Int
  | 0 => (1,3)
  | k+1 => let (a,b) := scaledPair k
           (b,(4*(k:Int)+7)*b-4*((k:Int)+1)*a)

theorem increasing (k : Nat) : 0 < (scaledPair k).1 ∧ (scaledPair k).1 < (scaledPair k).2 := by
  induction k with
  | zero => decide
  | succ k ih =>
    obtain ⟨h1,h2⟩ := ih
    have hk : 0 < 4*((k:Int)+1) := by omega
    have hp := Int.mul_pos hk (Int.sub_pos_of_lt h2)
    change 0 < (scaledPair k).2 ∧ (scaledPair k).2 <
      (4*(k:Int)+7)*(scaledPair k).2-4*((k:Int)+1)*(scaledPair k).1
    constructor
    · omega
    · grind

#print axioms increasing
end Weaving

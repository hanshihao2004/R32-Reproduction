// Local normalized sensitivity model. Temperatures in K, rate coefficients in m3/mol/s.
inline double etaFit(double mix){return 0.00027+0.71574*std::exp(1.9192*mix);}
inline double baseMix(double t){
 return .5*std::exp(-8.8+558/t-.00198*t-3.68e-6*t*t)+.1*std::exp(-14+2440/t-.000637*t-1.56e-6*t*t)+.4*2.65e-5*std::exp(799/(t-64.4));
}
inline double slopeMix(double t){return .4*(.00064*std::exp(1400/(t-171))-2.65e-5*std::exp(799/(t-64.4)));}
inline double factor(double invEta,double X,double a){return (invEta+a*(1-X))/(1+a);}

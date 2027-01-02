package com.gaiaspeak.app;
import java.nio.charset.StandardCharsets;
import java.util.*;
import java.util.regex.*;
/** Писмата, които този телефон носи. Чиста Java, за да се симулира и без телефон. */
public class MeshCore{
 public static final int CAP=400,PER_DEV=60,MAX=7400;public static final long TTL=60L*3600_000;
 public static final class P{public final String id,d,dev,j;public long t;public boolean up;P(String i,String d,String v,String j,long t){id=i;this.d=d;dev=v;this.j=j;this.t=t;}}
 private static final String U="([0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12})";
 private static final Pattern D=Pattern.compile("\"d\":\""+U+"\""),V=Pattern.compile("\"dev\":\""+U+"\""),I=Pattern.compile("\\\\\"id\\\\\":\\\\\""+U+"\\\\\"");
 private final LinkedHashMap<String,P> m=new LinkedHashMap<>();private final LinkedHashMap<Long,Long> gone=new LinkedHashMap<>();
 public synchronized P add(String j,long now,long t){if(j==null||j.length()>MAX||!j.startsWith("{\"v\":1,")||!j.endsWith("}"))return null;Matcher a=D.matcher(j),b=V.matcher(j),c=I.matcher(j);if(!a.find()||!b.find()||!c.find())return null;String id=c.group(1);if(m.containsKey(id)||gone.containsKey(h(id))||now-t>TTL)return null;
  int n=0;for(P p:m.values())if(p.dev.equals(b.group(1)))n++;if(n>=PER_DEV)return null;if(m.size()>=CAP){String o=m.keySet().iterator().next();drop(o,now);}P p=new P(id,a.group(1),b.group(1),j,Math.min(t,now));m.put(id,p);return p;}
 public synchronized void drop(String id,long now){if(m.remove(id)!=null){gone.put(h(id),now);if(gone.size()>4000)gone.remove(gone.keySet().iterator().next());}}
 public synchronized void tidy(long now){List<String> x=new ArrayList<>();for(P p:m.values())if(now-p.t>TTL)x.add(p.id);for(String i:x)drop(i,now);}
 public synchronized List<P> all(){return new ArrayList<>(m.values());}
 public synchronized int size(){return m.size();}
 public synchronized boolean has(long k){if(gone.containsKey(k))return true;for(String i:m.keySet())if(h(i)==k)return true;return false;}
 public synchronized Set<Long> have(){Set<Long> s=new LinkedHashSet<>();for(String i:m.keySet())s.add(h(i));return s;}
 public synchronized Set<Long> dead(){return new LinkedHashSet<>(gone.keySet());}
 /** четири байта, които се излъчват: еднакви ли са двата телефона, няма нужда да се свързват */
 public synchronized int digest(){long x=m.size();for(String i:m.keySet())x^=h(i);return(int)(x^(x>>>32));}
 public static long h(String id){return Long.parseUnsignedLong(id.replace("-","").substring(16),16);}
 /** разговорът между два телефона: какво имам, какво нямаш, край */
 public final class Talk{
  private final ArrayDeque<byte[]> q=new ArrayDeque<>();private int off=0;private byte[] in=new byte[0];private final long now;private boolean mine,his;public int got=0;
  public Talk(long now){this.now=now;tidy(now);Set<Long> s=have();byte[] b=new byte[s.size()*8];int i=0;for(long v:s)for(int k=7;k>=0;k--)b[i++]=(byte)(v>>>(8*k));put(1,b);}
  private void put(int t,byte[] b){byte[] r=new byte[b.length+4];r[0]=(byte)t;r[1]=(byte)(b.length>>16);r[2]=(byte)(b.length>>8);r[3]=(byte)b.length;System.arraycopy(b,0,r,4,b.length);q.add(r);}
  public synchronized byte[] next(int n){byte[] b=q.peek();if(b==null)return null;int e=Math.min(b.length,off+n);byte[] r=Arrays.copyOfRange(b,off,e);off=e;if(off==b.length){q.poll();off=0;}return r;}
  public synchronized boolean feed(byte[] x){byte[] y=new byte[in.length+x.length];System.arraycopy(in,0,y,0,in.length);System.arraycopy(x,0,y,in.length,x.length);in=y;
   while(in.length>=4){int l=((in[1]&255)<<16)|((in[2]&255)<<8)|(in[3]&255);if(l>40000)return false;if(in.length<4+l)break;byte[] b=Arrays.copyOfRange(in,4,4+l);int t=in[0];in=Arrays.copyOfRange(in,4+l,in.length);
    if(t==1){if(l%8!=0)return false;Set<Long> h=new HashSet<>();for(int i=0;i<l;i+=8){long v=0;for(int k=0;k<8;k++)v=v<<8|(b[i+k]&255);h.add(v);}for(P p:all())if(!h.contains(h(p.id))){byte[] j=p.j.getBytes(StandardCharsets.UTF_8);byte[] r=new byte[j.length+4];int a=(int)Math.max(0,(now-p.t)/1000);r[0]=(byte)(a>>24);r[1]=(byte)(a>>16);r[2]=(byte)(a>>8);r[3]=(byte)a;System.arraycopy(j,0,r,4,j.length);put(2,r);}put(3,new byte[0]);mine=true;}
    else if(t==2&&l>4){long a=((b[0]&255L)<<24)|((b[1]&255)<<16)|((b[2]&255)<<8)|(b[3]&255);if(add(new String(b,4,l-4,StandardCharsets.UTF_8),now,now-a*1000)!=null)got++;}
    else if(t==3)his=true;else return false;}
   return true;}
  public synchronized boolean done(){return mine&&his&&q.isEmpty();}
 }
}
